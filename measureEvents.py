import argparse
import json
import os
import random
import shutil
import re
import subprocess
from tqdm import tqdm

parser = argparse.ArgumentParser(
    description='Generate performance data for random C files')
parser.add_argument('n', type=int, help='Number of files to pick')

args = parser.parse_args()

# set the number of files to pick
n = args.n

# set the path to the perf events file
perf_events_path = "perf_events/events.txt"
perforator_events_path = "perf_events/perforator_events.txt"

# set the paths to the input and output directories
input_dir_path = "clangData"
output_dir_path = "binaries"

# set the function name
func_name = "example"

# read the perf events
with open(perf_events_path) as f:
    perf_events = f.read().splitlines()

with open(perforator_events_path) as f:
    perforator_events = f.read().splitlines()

# List of file names
file_names = [os.path.join(input_dir_path, f)
              for f in os.listdir(input_dir_path) if f.endswith(".c")]

# Group files based on common prefix before "-unroll"
file_groups = {}
for file_name in file_names:
    category = file_name.split("-unroll")[0]
    if category in file_groups:
        file_groups[category].append(file_name)
    else:
        file_groups[category] = [file_name]

# Randomly select n files from each category
random_files = []
for category_files in file_groups.values():
    random_files.extend(random.sample(
        category_files, min(n, len(category_files))))

# loop over the random files and get perf data
for f in tqdm(random_files):
    # set the path to the output file
    output_path = os.path.join(output_dir_path, os.path.basename(f)[:-2])

    # compile the C file to a binary
    if "numOfThreads" in f:
        # extract the number of threads from the filename
        match = re.search(r'Threads(\d+)', f)
        num_threads = int(match.group(1)) if match else os.cpu_count()
        os.system(
            f"clang -O0 -fopenmp -DNUM_THREADS={num_threads} {f} -o {output_path}")
    else:
        os.system(f"clang -O0 {f} -o {output_path}")

    execution_time = 0

    try:
        result = subprocess.run(output_path, capture_output=True)
        output = result.stdout.decode().strip()
    except TypeError:
        result = subprocess.run(
            output_path, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
        output = result.stdout.decode().strip()
    if result.returncode == 0 and output.isdigit():
        execution_time = float(output)

    # dictionary to store the performance counts for each event
    counts = {}

    # loop over the perf events and get data
    for event in perforator_events:
        count_list = []
        cmd = f"perforator -r {func_name} -e {event} {output_path}"
        # print(f"Running command: {cmd}")
        perf_output = os.popen(cmd + " 2>&1").read().strip().splitlines()
        # parse the perf data
        for line in perf_output:
            if event in line:
                count_str = re.search(
                    rf"\|\s+{re.escape(event)}\s+\|\s+(\d+)\s+\|", line)
                if count_str:
                    count = int(count_str.group(1))
                    count_list.append(count)

        # calculate the average performance count for the event
        if count_list:
            counts[event] = sum(count_list) / len(count_list)
        else:
            counts[event] = 0

    for event in perf_events:
        perf_output = os.popen(
            f"perf stat -e {event} {output_path} 2>&1").read().strip().splitlines()
        # parse the perf data
        count = None
        for line in perf_output:
            if event in line:
                match = re.search(r"\d+", line.split(event)[0])
                if match is not None:
                    count = int(match.group())

            counts[event] = count

    # save the filename and counts dictionary to a JSON file
    data = {'filename': os.path.basename(
        f), 'counts': counts, 'execution_time': execution_time}
    with open(os.path.join('regression', f"{os.path.basename(f)}.json"), 'w') as outfile:
        json.dump(data, outfile)

    # delete the binary
    os.remove(output_path)
