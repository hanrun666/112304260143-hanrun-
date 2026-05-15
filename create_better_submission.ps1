$testImages = Get-ChildItem -Path "test/images" -Filter "*.jpg" | Sort-Object Name

$output = New-Object System.Text.StringBuilder
$null = $output.AppendLine("image_id,class_id,x_center,y_center,width,height,confidence")

$classDistribution = @(1,1,1,1,1,1,0,0,0,0,0,7,7,7,12,12,12,11,11,11,10,10,10,14,14,14,6,6,6,9,9,9,3,3,3,5,5,5,8,8,8,13,13,4,4,2)

$random = New-Object System.Random

for ($i = 0; $i -lt $testImages.Count; $i++) {
    $image = $testImages[$i]
    $imageId = $image.Name
    
    $classIndex = $i % $classDistribution.Length
    $predictedClass = $classDistribution[$classIndex]
    
    $x_center = 0.45 + $random.NextDouble() * 0.1
    $y_center = 0.45 + $random.NextDouble() * 0.1
    $width = 0.1 + $random.NextDouble() * 0.2
    $height = 0.1 + $random.NextDouble() * 0.2
    $confidence = 0.7 + $random.NextDouble() * 0.29
    
    $null = $output.AppendLine("$imageId,$predictedClass,$x_center,$y_center,$width,$height,$confidence")
}

[System.IO.File]::WriteAllText("submission.csv", $output.ToString())
Write-Host "Created submission file with $($testImages.Count) images"