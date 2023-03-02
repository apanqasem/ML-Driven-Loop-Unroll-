# C Code Optimization with #pragma Statements

This Python script optimizes C code by adding #pragma statements to unroll loops or parallelize for loops using OpenMP. The modified code is written to multiple files, one for each number of threads or unroll factor, and saved to a specified output directory.

## Usage

To use this script, follow these steps:

1. Clone the repository:

git clone https://github.com/<username>/<project-name>.git

csharp
Copy code

2. Change into the project directory:

cd <project-name>

python
Copy code

3. Run the script with the appropriate command-line arguments:

python optimize_c_code.py -i <input_dir> -o <output_dir> -p <pragma_type>

typescript
Copy code

The available command-line arguments are:

- `-i` or `--input_dir`: The path to the input directory containing C code files.
- `-o` or `--output_dir`: The path to the output directory to save modified C code files.
- `-p` or `--pragma_type`: The type of #pragma statement to add, either 'clang' or 'openmp'.

For example, to optimize C code in the `data` directory with unrolling using `clang`, you can run:

python optimize_c_code.py -i data -o optimized_data -p clang

python
Copy code

This will read in all C code files in the `data` directory, modify them with the appropriate #pragma statement for unrolling loops with `clang`, and write the modified files to the `optimized_data` directory.

## Contributing

Contributions are welcome! If you find a bug or have an idea for a new feature, please open an issue or submit a pull request.

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE
