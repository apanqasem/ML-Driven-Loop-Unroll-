import pandas as pd
import matplotlib.pyplot as plt

# Read the CSV file into a pandas DataFrame
df = pd.read_csv('output.csv')

# Create a dictionary to store the groups of files
groups = {}

# Loop through the rows of the DataFrame
for i, row in df.iterrows():
    # Get the file name without the "-unrollX.c" suffix
    file_name = row['File'].split('-')[0]

    # Get the unroll factor
    unroll_factor = row['Unroll Factor']

    # If the file name is not already in the dictionary, create a new group
    if file_name not in groups:
        groups[file_name] = {'x': [], 'y': []}

    # Add the unroll factor and time values to the group
    groups[file_name]['x'].append(unroll_factor)
    groups[file_name]['y'].append(row['Time'])

# Loop through the groups and create a scatter plot for each group
for group_name, group_data in groups.items():
    print(group_name)
    # Get the lowest point
    lowest_point_index = group_data['y'].index(min(group_data['y']))

    # Create the scatter plot
    plt.scatter(group_data['x'], group_data['y'])
    plt.scatter(group_data['x'][lowest_point_index], group_data['y'][lowest_point_index], c='red')
    plt.text(group_data['x'][lowest_point_index], group_data['y'][lowest_point_index], str(group_data['x'][lowest_point_index]))
    plt.title(group_name)
    plt.xlabel('Unroll Factor')
    plt.ylabel('Time')
    plt.savefig(f"{group_name}.png")
    plt.clf()

