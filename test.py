import argparse
import subprocess
import os
import re
import csv
from tqdm import tqdm

# parse the command line arguments
parser = argparse.ArgumentParser(description='Compile and run C files with different unroll factors and capture execution times')
parser.add_argument('-n', '--num_runs', type=int, default=5, help='number of times to run the binary')
parser.add_argument('-d', '--data_folder', type=str, default='newData', help='path to the folder containing the C files')
parser.add_argument('--use_openmp', action='store_true', help='compile using OpenMP')
args = parser.parse_args()

# set the folder and file names
bin_folder = 'binaries'
output_file = 'output.csv'

# create the binaries folder if it doesn't exist
if not os.path.exists(bin_folder):
    os.makedirs(bin_folder)

# create the CSV file and write the header
if args.use_openmp:
    with open(output_file, 'w', newline='') as f:
        writer = csv.writer(f)
        writer.writerow(['File', 'Unroll Factor', 'Num Threads', 'Time'])
else:
    with open(output_file, 'w', newline='') as f:
        writer = csv.writer(f)
        writer.writerow(['File', 'Unroll Factor', 'Time'])

# iterate over the C files in the data folder with a progress bar
for filename in tqdm(os.listdir(args.data_folder), desc='Compiling and Running C files'):
    if filename.endswith('.c'):
        # extract the unroll factor from the filename
        match = re.search(r'unroll(\d+)', filename)
        unroll_factor = int(match.group(1)) if match else 0

        # set the paths and command
        source_file = os.path.join(args.data_folder, filename)
        binary_file = os.path.join(bin_folder, os.path.splitext(filename)[0])

        if args.use_openmp:
            # extract the number of threads from the filename
            match = re.search(r'Threads(\d+)', filename)
            num_threads = int(match.group(1)) if match else os.cpu_count()

            command = f'clang -O0 -fopenmp -DNUM_THREADS={num_threads} {source_file} -o {binary_file}'
        else:
            command = f'clang -O0 {source_file} -o {binary_file}'

        # compile the C file using Clang with -O0 or OpenMP
        try:
            subprocess.run(command, shell=True, check=True, capture_output=True)
        except TypeError:
            subprocess.run(command, shell=True, check=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE)

        # run the binary multiple times and capture the average execution time
        execution_times = []
        for i in range(args.num_runs):
            try:
                result = subprocess.run(binary_file, capture_output=True)
                output = result.stdout.decode().strip()
            except TypeError:
                result = subprocess.run(binary_file, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
                output = result.stdout.decode().strip()
            if result.returncode == 0 and output.isdigit():
                time = float(output)
                execution_times.append(time)
        execution_time = sum(execution_times) / len(execution_times) if execution_times else 0

        # run the binary using perf and capture the events
        perf_file = f'{binary_file}.perf'
        command = f'perf record -e cycles -o {perf_file} {binary_file}'
        subprocess.run(command, shell=True, check=True)

        # analyze the perf events
        command = f'perf report -i {perf_file}'
        subprocess.run(command, shell=True, check=True)

        # remove the perf file
        os.remove(perf_file)

        # write the results to the CSV file
        if args.use_openmp:
            with open(output_file, 'a', newline='') as f:
                writer = csv.writer(f)
                writer.writerow([filename, unroll_factor, num_threads, execution_time])
        else:
            with open(output_file, 'a', newline='') as f:
                writer = csv.writer(f)
                writer.writerow([filename, unroll_factor, execution_time])

        # remove the binary file
        os.remove(binary_file)

