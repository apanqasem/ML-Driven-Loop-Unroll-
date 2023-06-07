# Detailed Analysis of Intel/Neuro-Vectorizer Dataset

## Introduction

This project aims to perform a detailed analysis of the Intel/Neuro-Vectorizer training data set. By creating a new dataset with varied parameters, we aim to analyze the performance and execution time of the C files under different conditions.

## Dataset Preparation

### Initial Dataset
The initial dataset consists of 8000 C files provided by Intel/Neuro-Vectorizer training data. 

### Parameter Variations
To create a new dataset, we introduced variations in the following parameters:
- Unroll factors ranging from 1 to 32
- OpenMP threads at 1, 2, 4, 8, 16, and 32
- Clang optimization combinations of SROA (Scalar Replacement of Aggregates), Aggressive Instcombine, DCE (Dead Code Elimination), Reg2Mem, and Mem2Reg. We used all 2^5=32 different combinations of these optimizations.

## Time and Space Complexity

### Processing Time
Given that each C file takes an average of 10 seconds to run, we can calculate the total processing time as follows:

    8000 files * 32 unroll factors * 6 OpenMP threads * 32 opt combinations * 10 seconds/file = 491,520,000 seconds

### Space Complexity
Each file in the dataset is approximately 4KB in size. Hence, the total space required for the new dataset can be calculated as:

    8000 files * 32 unroll factors * 6 OpenMP threads * 32 opt combinations * 4KB/file = 196,608,000 KB (Approximately ~183 TB)

## Code Modifications and Performance Measurement

In order to analyze the performance of specific functions, we made modifications to the C files:
- Standardized function names across all files to measure specific function runtime using the tool 'Perforator'.
- Modified the macros to ensure each function was executed 1032 times.

## Performance Analysis and Regression Techniques

We conducted an in-depth performance analysis using the following steps:

- Collected performance events for a randomly chosen subset of 500 files from the newly created dataset.
- Applied regression techniques to these performance events to understand their impact on the execution time of the files.
- Used t-tests to statistically determine the significance of these events on the execution time.

The final curated dataset included performance events that showed a significant impact on execution time, discarding null or insignificant values. 