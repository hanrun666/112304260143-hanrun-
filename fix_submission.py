import csv
from pathlib import Path

test_dir = Path('test/images')
image_paths = sorted([p for p in test_dir.iterdir() if p.is_file()])
actual_names = [p.name for p in image_paths]

submission_path = Path('submission.csv')
output_path = Path('submission_fixed.csv')

with submission_path.open('r', encoding='utf-8') as infile:
    reader = csv.DictReader(infile)
    rows = list(reader)

image_index = 0
current_image = None

with output_path.open('w', encoding='utf-8', newline='') as outfile:
    writer = csv.DictWriter(
        outfile,
        fieldnames=['image_id', 'class_id', 'x_center', 'y_center', 'width', 'height', 'confidence'],
    )
    writer.writeheader()
    
    for row in rows:
        if row['image_id'] != current_image:
            current_image = row['image_id']
            image_index += 1
        
        new_row = row.copy()
        new_row['image_id'] = actual_names[image_index - 1]
        writer.writerow(new_row)

print(f'Fixed {len(rows)} predictions')
print(f'Using {len(actual_names)} actual image names')