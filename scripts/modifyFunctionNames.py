import re
import os

dir_path = 'training_data' # Change this to the directory path containing your C files

for filename in os.listdir(dir_path):
    if filename.endswith('.c'): # Only process C files
        with open(os.path.join(dir_path, filename), 'r+') as f:
            contents = f.read()
            matches = re.findall(r'BENCH\(\"(.+?)\",\s*(.+?\))\s*,\s*(.+?),', contents)
            for match in matches:
                lowercase_arg = match[0].lower()
                contents = re.sub(lowercase_arg, 'example', contents)
            f.seek(0)
            f.write(contents)
            f.truncate()

