#!/bin/bash

# Store the header.h and header.c file contents in variables
header_c=$(<header.c)

# Loop through all C files in the data folder
for filename in $1/*.c; do
  # Read the contents of the current file into a variable
  file_contents=$(<"$filename")

  # Replace "#include "header.h"" with the contents of header.h and header.c
  file_contents="${file_contents/\#include \"header.h\"/$header_c}"

  # Overwrite the original file with the modified contents
  echo "$file_contents" > "$filename"
done

