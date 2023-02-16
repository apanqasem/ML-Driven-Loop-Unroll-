import os

def add_pragma(input_file, output_dir, unroll_factor):
    with open(input_file, 'r') as f:
        c_code = f.read()
    lines = c_code.split('\n')
    new_lines = []
    for line in lines:
        if 'for (' in line:
            new_lines.append('#pragma clang loop unroll_count({})'.format(unroll_factor))
        new_lines.append(line)
    new_c_code = '\n'.join(new_lines)

    file_name, file_extension = os.path.splitext(os.path.basename(input_file))
    output_file = os.path.join(output_dir, f'{file_name}-unroll{unroll_factor}{file_extension}')
    with open(output_file, 'w') as f:
        f.write(new_c_code)

input_dir = 'data'
output_dir = 'newData'

if not os.path.exists(output_dir):
    os.makedirs(output_dir)

for unroll_factor in range(1, 33):
    for file_name in os.listdir(input_dir):
        if file_name.endswith('.c'):
            input_file = os.path.join(input_dir, file_name)
            add_pragma(input_file, output_dir, unroll_factor)

