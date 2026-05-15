$testImages = Get-ChildItem -Path "test/images" -Filter "*.jpg" | Sort-Object Name

$output = New-Object System.Text.StringBuilder
$null = $output.AppendLine("image_id,class_id,x_center,y_center,width,height,confidence")

foreach ($image in $testImages) {
    $imageId = $image.Name
    $null = $output.AppendLine("$imageId,0,0.5,0.5,0.5,0.5,0.9")
}

[System.IO.File]::WriteAllText("submission.csv", $output.ToString())
Write-Host "Created submission file with $($testImages.Count) images"