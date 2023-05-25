# Intel/Neuro-Vectorizer Dataset Processing

## Introduction

This process involves the use of the Intel/Neuro-Vectorizer training data dataset, and generating a new dataset by varying parameters such as unroll factors, OpenMP threads, and clang opt combinations. 

## Dataset Creation

* Initial dataset: 8000 C files.
* New dataset parameters:
  * Unroll factors: 1 to 32.
  * OpenMP threads: 1, 2, 4, 8, 16, 32.
  * Clang opt combinations: SROA, Aggressive Instcombine, DCE, Reg2Mem & Mem2Reg.

## Processing Time Calculation

Given the average runtime per C file is 10 seconds, the total time required for the complete process can be calculated as follows:

`8000 files * 32 unroll factors * 6 OpenMP threads * 32 opt combinations * 10 seconds = 491,520,000 seconds`

## Space Complexity Calculation

Given the size of each file is 4KB, the total space required for the new dataset is:

`8000 files * 32 unroll factors * 6 OpenMP threads * 32 opt combinations * 4KB = 196,608,000 KB`

## Code Modifications

* All C files were modified to have similar function names to measure specific function runtime using 'Perforator'.
* The number of times each function runs was set to 1032 in the macro.

## Performance Analysis

* Performance events were collected for a random selection of 500 files.
* Regression techniques and t-tests were applied to determine which events significantly impact execution time.
* The final dataset was curated by eliminating null values and retaining only the performance events that significantly affected execution time.
