try {
    $scriptDir = $PSScriptRoot
    if (-not $scriptDir) { $scriptDir = "D:\BigData\Assignment3\report" }
    $docxPath = Join-Path $scriptDir "HW3_Report.docx"
    $pdfPath = Join-Path $scriptDir "HW3_Report.pdf"

    $word = New-Object -ComObject Word.Application
    $word.Visible = $false
    Write-Output "Word COM is available"
    $doc = $word.Documents.Open($docxPath)
    $doc.SaveAs([ref]$pdfPath, [ref]17) # 17 is wdFormatPDF
    $doc.Close()
    $word.Quit()
    Write-Output "Converted $pdfPath successfully!"
} catch {
    Write-Output "Error: $_"
}
