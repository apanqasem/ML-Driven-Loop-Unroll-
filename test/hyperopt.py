from hyperopt import fmin, tpe, hp
import subprocess
import time

# Define the function to minimize


def objective(args):
    unroll, threads = args['unroll'], args['threads']

    # Modify your code according to the given parameters here.
    # This will depend on how your code is structured and how the unroll factor,
    # number of threads, and optimization flags are specified.

    # Run your code and time its execution
    start_time = time.time()
    subprocess.run(['gcc', '-O', '-funroll-loops=' + str(unroll),
                   '-fopenmp', '-pthread=' + str(threads), 'test.c'])
    end_time = time.time()

    return end_time - start_time


# Define the space of parameters to search over
space = {
    'unroll': hp.choice('unroll', list(range(1, 33))),
    'threads': hp.choice('threads', [1, 2, 4, 8, 16, 32]),
    # 'opts': hp.choice('opts', list(range(5))),  # assuming your optimization flags can be represented as integers from 0 to 4
}

# Minimize the objective over the space
best = fmin(objective, space, algo=tpe.suggest, max_evals=1000)

print(best)
