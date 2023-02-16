import os
import re
import csv
import subprocess

def compile_and_run(file_path, binary_name):
    print(file_path)
    compile_command = f'clang -O0 {file_path} -o {binary_name}'
    subprocess.run(compile_command, shell=True, check=True)

    run_command = f'perf stat -r 1 ./{binary_name}'
    result = subprocess.run(run_command, shell=True, check=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE)

    output = result.stderr.decode()

    elapsed_time = re.search(r"([0-9]+\.[0-9]+)\sseconds\s", output).group(1)

    print(elapsed_time)
    os.remove(binary_name)

    return elapsed_time

# def measure_time(input_file, binary_name_prefix):
#     file_name, file_extension = os.path.splitext(os.path.basename(input_file))
#     binary_name = binary_name_prefix + file_name
#     compile_and_run(input_file, binary_name)
#
#     results = []
#     for unroll_factor in range(1, 33):
#         binary_name = binary_name_prefix + file_name + f'-unroll{unroll_factor}'
#         file_path = file_name + f'-unroll{unroll_factor}' + file_extension
#         time = compile_and_run(file_path, binary_name)
#         results.append((unroll_factor, time))
#
#     return results
#
# def measure_time(input_file, binary_name_prefix):
#     file_name, file_extension = os.path.splitext(os.path.basename(input_file))
#     binary_name = binary_name_prefix + file_name
#     compile_and_run(input_file, binary_name)
#
#     results = []
#     for file in os.listdir(input_dir):
#         if file.endswith('.c') and file.startswith(file_name + '-unroll'):
#             unroll_factor = int(re.search(r'unroll(\d+)', file).group(1))
#             binary_name = binary_name_prefix + file
#             file_path = os.path.join(input_dir, file)
#             time = compile_and_run(file_path, binary_name)
#             results.append((unroll_factor, time))
#
#     return results
def measure_time(input_file, binary_name):
    file_name, file_extension = os.path.splitext(os.path.basename(input_file))
    elapsed_time = compile_and_run(input_file, binary_name)

    unroll_factor = re.search(r"-unroll(\d+)", file_name)
    if unroll_factor:
        unroll_factor = int(unroll_factor.group(1))
    else:
        unroll_factor = 1

    return [(unroll_factor, elapsed_time)]



input_dir = 'newData'
binary_dir = 'binaries'

if not os.path.exists(binary_dir):
    os.makedirs(binary_dir)

results = []
for file_name in os.listdir(input_dir):
    if file_name.endswith('.c'):
        input_file = os.path.join(input_dir, file_name)
        file_results = measure_time(input_file, os.path.join(binary_dir, file_name))
        results.append((file_name, file_results))

with open('results.csv', 'w') as f:
    writer = csv.writer(f)
    writer.writerow(['File', 'Unroll Factor', 'Time'])
    for file_name, file_results in results:
        for unroll_factor, time in file_results:
            writer.writerow([file_name, unroll_factor, time])

