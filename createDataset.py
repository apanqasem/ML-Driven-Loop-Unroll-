import argparse
import os

def add_pragma(input_file, output_dir, pragma_type):
    """
    Reads in C code from a file, adds a #pragma statement to optimize the last for loop in the code,
    and writes the modified code to multiple files in a specified output directory, one file for each
    number of threads or unroll factor.

    Parameters:
    input_file (str): the path to the input file to modify
    output_dir (str): the path to the output directory to save modified files
    pragma_type (str): either 'clang' or 'openmp' to indicate the type of #pragma to add

    Returns:
    None
    """
    with open(input_file, 'r') as f:
        c_code = f.read()

    # Find the last for loop in the code
    lines = c_code.split('\n')
    for_loop_line_numbers = [i for i, line in enumerate(lines) if 'for (' in line]
    if len(for_loop_line_numbers) > 0:
        last_for_loop_line_number = for_loop_line_numbers[-1]
    else:
        last_for_loop_line_number = -1
    # Write a modified copy of the code to a new file for each number of threads or unroll factor
    if pragma_type == 'all':
        clang_pragma_factor_range = range(1, 33)
        openmp_pragma_factor_range = [1, 2, 4, 8, 16, 32]
        output_file_pattern = '{}-unroll{}-numOfThreads{}{}'
    elif pragma_type == 'clang':
        clang_pragma_factor_range = range(1, 33)
        openmp_pragma_factor_range = []
        output_file_pattern = '{}-unroll{}{}'
    elif pragma_type == 'openmp':
        clang_pragma_factor_range = []
        openmp_pragma_factor_range = [1, 2, 4, 8, 16, 32]
        output_file_pattern = '{}-numOfThreads{}{}'

    for clang_pragma_factor in clang_pragma_factor_range:
        for openmp_pragma_factor in openmp_pragma_factor_range:
            # Add the appropriate #pragma statements before the last for loop
            new_lines = []
            for i, line in enumerate(lines):
                if i == last_for_loop_line_number:
                    if pragma_type == 'all' or pragma_type == 'openmp':
                        new_lines.append('#pragma omp parallel for num_threads({})'.format(openmp_pragma_factor))
                    if pragma_type == 'all' or pragma_type == 'clang':
                        new_lines.append('#pragma clang loop unroll_count({})'.format(clang_pragma_factor))
                new_lines.append(line)
            new_c_code = '\n'.join(new_lines)

            # Write the modified code to a new file in the output directory
            file_name, file_extension = os.path.splitext(os.path.basename(input_file))
            output_file_name = output_file_pattern.format(file_name, clang_pragma_factor, openmp_pragma_factor, file_extension)
            output_file_path = os.path.join(output_dir, output_file_name)
            with open(output_file_path, 'w') as f:
                f.write(new_c_code)

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='Optimize C code with #pragma statements')
    parser.add_argument('-i', '--input_dir', type=str, default='data', help='Path to the input directory containing C code files')
    parser.add_argument('-o', '--output_dir', type=str, default='optimized_data', help='Path to the output directory to save modified C code files')
    parser.add_argument('-p', '--pragma_type', type=str, choices=['clang', 'openmp', 'all'], default='clang', help='Type of #pragma statement to add')
    args = parser.parse_args()

    # Create the output directory if it doesn't exist
    if not os.path.exists(args.output_dir):
        os.makedirs(args.output_dir)

    # Loop over all files in the input directory and modify them with the appropriate #pragma statement
    for file_name in os.listdir(args.input_dir):
        if file_name.endswith('.c'):
            input_file = os.path.join(args.input_dir, file_name)
            add_pragma(input_file, args.output_dir, args.pragma_type)
