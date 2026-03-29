import os
import json

photos_dir = 'photos'
json_file = 'photos.json'


files = []
for file_name in os.listdir(photos_dir):
    if os.path.isfile(os.path.join(photos_dir, file_name)):
        files.append(file_name)

with open(json_file, 'w', encoding='utf-8') as f:
    json.dump(files, f, ensure_ascii=False, indent=4)

print(f'Updated {json_file} with {len(files)} files')
