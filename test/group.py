import os

# Function to extract variable names and numeric values from a C file
def extract_vars_values(file_path):
    var_set = set()
    val_set = set()
    with open(file_path, 'r') as f:
        for line in f:
            words = line.split()
            if len(words) < 3 or words[1] != '=':
                continue
            var_set.add(words[0])
            try:
                val = float(words[2])
                val_set.add(val)
            except ValueError:
                continue
    return (var_set, val_set)

# Directory containing the C files to analyze
dir_path = '../training_data/'

# Dictionary to store the variable and value sets for each file
var_val_dict = {}

# Loop over all .c files in the directory
for filename in os.listdir(dir_path):
    if not filename.endswith('.c'):
        continue
    file_path = os.path.join(dir_path, filename)
    var_set, val_set = extract_vars_values(file_path)
    var_val_dict[file_path] = (var_set, val_set)

# Function to compare two sets of variables and values
def sets_equal(sets1, sets2):
    return sets1 == sets2

# Dictionary to store the groups of similar files
file_groups = {}

# Loop over all file pairs and group together files that have identical variables and values
for file_path1, sets1 in var_val_dict.items():
    for file_path2, sets2 in var_val_dict.items():
        if file_path1 == file_path2:
            continue
        if sets_equal(sets1, sets2):
            # Add both files to the same group
            if file_path1 in file_groups:
                file_groups[file_path1].add(file_path2)
            elif file_path2 in file_groups:
                file_groups[file_path2].add(file_path1)
            else:
                file_groups[file_path1] = set([file_path1, file_path2])

# Print the groups of similar files
for group in file_groups.values():
    print('Files with identical variables and values:')
    for file_path in group:
        print(file_path)
    print()

