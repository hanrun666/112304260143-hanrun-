$imageNames = Get-ChildItem -Path "test/images" -Filter "*.jpg" | Sort-Object Name | ForEach-Object { $_.Name }
$submission = Get-Content "submission.csv"
$output = @()
$output += $submission[0]

$currentImageIndex = 0
$currentImageName = $null

for ($i = 1; $i -lt $submission.Length; $i++) {
    $line = $submission[$i]
    $parts = $line -split ','
    $imageId = $parts[0]
    
    if ($imageId -ne $currentImageName) {
        $currentImageName = $imageId
        $currentImageIndex++
    }
    
    $newLine = $imageNames[$currentImageIndex - 1] + "," + ($parts[1..($parts.Length - 1)] -join ',')
    $output += $newLine
}

$output | Out-File -FilePath "submission.csv" -Encoding utf8 -NoNewline
Write-Host "Fixed submission file with $($imageNames.Count) unique images"