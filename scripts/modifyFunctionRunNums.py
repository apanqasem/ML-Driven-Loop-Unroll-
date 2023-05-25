import re
import os

dir_path = 'training_data' # Change this to the directory path containing your C files

for filename in os.listdir(dir_path):
    if filename.endswith('.c'): # Only process C files
        with open(os.path.join(dir_path, filename), 'r') as f:
            contents = f.read()
            matches = re.findall(r'BENCH\(\"(.+?)\",\s*(.+?\))\s*,\s*(.+?),', contents)
            for match in matches:
                match = list(match) # Convert tuple to list to modify the value
                match[2] = '1024' # Replace third argument with 1024
                new_contents = re.sub(r'BENCH\(\"(.+?)\",\s*(.+?\))\s*,\s*(.+?),', f'BENCH("{match[0]}", {match[1]}, 1024,', contents)
                with open(os.path.join(dir_path, filename), 'w') as new_file:
                    new_file.write(new_contents)

