#!/bin/bash

for file in data/*.c; do
    mv "$file" "${file%.c}-unroll0.c"
done

