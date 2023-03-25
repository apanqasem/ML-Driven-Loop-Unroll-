import os
import pandas as pd
import json

# set the path to the directory containing the JSON files
json_dir_path = "regression"

# create an empty data frame
df = pd.DataFrame()

# loop over the JSON files in the directory
for filename in os.listdir(json_dir_path):
    if filename.endswith(".json"):
        # load the JSON file into a data frame
        with open(os.path.join(json_dir_path, filename)) as f:
            data = json.load(f)
            counts = data["counts"]

        # extract the perf event names from the counts dictionary
        perf_events = list(counts.keys())

        # create a row for the data frame
        row = {"filename": data["filename"], "execution_time": data["excecution_time"]}
        for event in perf_events:
            row[event] = counts[event]

        # add the row to the data frame
        df = df.append(row, ignore_index=True)

# save the data frame to a CSV file
df.to_csv("merged.csv", index=False)

