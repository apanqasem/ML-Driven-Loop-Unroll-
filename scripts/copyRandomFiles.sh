#!/bin/bash

# read the value of n from the first command-line argument
n=$1

# copy the first n files from the training_data folder to the data folder
counter=0
for file in training_data/*; do
    if [ $counter -lt $n ]; then
        cp $file data/
        ((counter++))
    else
        break
    fi
done

echo "$n files copied from training_data to data"

