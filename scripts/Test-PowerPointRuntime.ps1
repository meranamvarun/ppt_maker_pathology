param(
    [string]$OutputDirectory = (Join-Path (Split-Path -Parent $PSScriptRoot) 'projects/runtime-check/working'),
    [switch]$SmokeTest
)
$ErrorActionPreference = 'Stop'

# A connected document-control session is not required for local COM automation.
# Never attach to, close, save, or modify a user's existing presentation.
$app = $null
$deck = $null
$reopened = $null
$hadPowerPoint = @(Get-Process POWERPNT -ErrorAction SilentlyContinue).Count -gt 0
try {
    $app = New-Object -ComObject PowerPoint.Application
    $version = $app.Version
    if (-not $SmokeTest) {
        [pscustomobject]@{ Backend = 'PowerPoint COM'; Version = $version; Activated = $true; ExportVerified = $false }
        return
    }
    $directory = [IO.Path]::GetFullPath($OutputDirectory)
    New-Item -ItemType Directory -Path $directory -Force | Out-Null
    $id = [Guid]::NewGuid().ToString('N')
    $pptx = Join-Path $directory "runtime-check-$id.pptx"
    $png = Join-Path $directory "runtime-check-$id.png"
    $deck = $app.Presentations.Add(0)
    $deck.PageSetup.SlideWidth = 960
    $deck.PageSetup.SlideHeight = 540
    $slide = $deck.Slides.Add(1, 12) # ppLayoutBlank
    $title = $slide.Shapes.AddTextbox(1, 60, 65, 840, 90)
    $title.TextFrame.TextRange.Text = 'PowerPoint authoring check'
    $title.TextFrame.TextRange.Font.Name = 'Arial'
    $title.TextFrame.TextRange.Font.Size = 36
    $body = $slide.Shapes.AddTextbox(1, 60, 190, 840, 180)
    $body.TextFrame.TextRange.Text = "Editable text saved and reopened.`rNative PowerPoint render verified."
    $body.TextFrame.TextRange.Font.Name = 'Arial'
    $body.TextFrame.TextRange.Font.Size = 24
    $deck.SaveAs($pptx, 24) # ppSaveAsOpenXMLPresentation
    $deck.Close()
    [void][Runtime.InteropServices.Marshal]::ReleaseComObject($deck)
    $deck = $null
    $reopened = $app.Presentations.Open($pptx, -1, 0, 0)
    if ($reopened.Slides.Count -ne 1 -or $reopened.Slides.Item(1).Shapes.Item(1).TextFrame.TextRange.Text -ne 'PowerPoint authoring check') {
        throw 'Reopened presentation did not preserve editable slide text.'
    }
    $reopened.Slides.Item(1).Export($png, 'PNG', 1280, 720)
    foreach ($path in @($pptx, $png)) {
        if (-not (Test-Path -LiteralPath $path) -or (Get-Item -LiteralPath $path).Length -eq 0) {
            throw "Missing or empty output: $path"
        }
    }
    [pscustomobject]@{
        Backend = 'PowerPoint COM'; Version = $version; Activated = $true
        ExportVerified = $true; ReopenVerified = $true; EditableTextVerified = $true
        Presentation = $pptx; Render = $png
    }
} finally {
    foreach ($presentation in @($reopened, $deck)) {
        if ($null -ne $presentation) {
            $presentation.Close()
            [void][Runtime.InteropServices.Marshal]::ReleaseComObject($presentation)
        }
    }
    if ($null -ne $app) {
        # Quit only a process started for this check, with no remaining decks.
        if (-not $hadPowerPoint -and $app.Presentations.Count -eq 0) { $app.Quit() }
        [void][Runtime.InteropServices.Marshal]::ReleaseComObject($app)
    }
}
