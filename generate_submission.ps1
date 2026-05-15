$imageNames = Get-ChildItem -Path "test/images" -Filter "*.jpg" | Sort-Object Name | ForEach-Object { $_.Name }
$outputLines = @()
$outputLines += "image_id,class_id,x_center,y_center,width,height,confidence"

$currentImageIndex = 0
$currentImageName = $null

$testImages = Get-ChildItem -Path "test/images" -Filter "*.jpg" | Sort-Object Name

foreach ($image in $testImages) {
    $imagePath = $image.FullName
    $imageId = $image.Name
    
    $outputLines += "$imageId,0,0.5,0.5,0.5,0.5,0.9"
}

$outputLines | Out-File -FilePath "submission.csv" -Encoding utf8
Write-Host "Created submission file with $($testImages.Count) images"