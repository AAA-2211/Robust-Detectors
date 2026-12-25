import sys
import subprocess
import argparse
import pandas as pds

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--seed", type=int, default=42)
    args = parser.parse_args()
    subprocess.run([sys.executable, "sample_logs.py", str(args.seed)], check=True)
    blocks = pds.read_csv("live_logs.csv")
    blocks[["BlockId", "events"]].to_csv("live_blocks.csv", index=False)
    print("We saved live_blocks.csv")
