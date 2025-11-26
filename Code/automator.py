'''
this is a helper script that we use to automate running brute force algorithm across all instances
'''

import subprocess
import os, sys, multiprocessing

def run_command(file):
    print(f'Working on {os.path.basename(file)}\n')
    command = ['python3', 'exec.py', '-inst', f'{file}', '-alg', 'BF', '-time', '600']
    subprocess.run(command)

if __name__ == '__main__':
    file_path = str(sys.argv[1])
    files = [os.path.join(file_path, x) for x in os.listdir(file_path) if x.endswith('.tsp')]
    with multiprocessing.Pool(4) as pool:
        pool.map(run_command, files)


