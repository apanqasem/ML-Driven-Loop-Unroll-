import re
import subprocess

# Run perf list --no-desc command and capture output
output = subprocess.check_output(['perf', 'list', '--no-desc'])

# Decode output from bytes to string
output_str = output.decode()

# Split output into lines
lines = output_str.split('\n')

# Extract events from lines
events = []
pattern = re.compile(r'\s*\[')
for line in lines:
    # Check if line is not empty and doesn't match pattern
    if line.strip() and not pattern.match(line):
        # Extract event name
        event = line.split()[0]
        events.append(event)

# Write events to file
with open('events.txt', 'w') as f:
    f.write('\n'.join(events))
