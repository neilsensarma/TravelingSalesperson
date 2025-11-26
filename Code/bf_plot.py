'''
this is a helper code that we used to generate plots for multiple runs of brute force
'''
import pandas as pd
import matplotlib.pyplot as plt
import sys, os

def main():
    file_path = str(sys.argv[1])
    files = [f for f in os.listdir(file_path) if '_BF_' in f]
    d = {}
    for f in files:
        instance, x = f.split('_')[0], f.split('_')[2]
        if instance not in d:
            d[instance] = {}
        file = os.path.join(file_path, f)
        with open(file, 'r') as f:
            d[instance][x] = int([x for x in f.read().strip().split()][0])

    df = pd.DataFrame(d)
    
    plt.figure(figsize=(12, 6))

    for city in df.columns:
        plt.plot(df.index.astype(int), df[city].astype(float), marker='o', label=city)

    plt.xlabel("Time Cutoff in seconds")
    plt.ylabel("Solution Quality / Tour Cost")
    plt.title("Brute Force TSP / Solution Quality Over Time")
    plt.legend(loc="upper left", bbox_to_anchor=(1.05, 1))
    plt.grid(True)
    plt.tight_layout()
    plt.show()
    

if __name__ == '__main__':
    main()
