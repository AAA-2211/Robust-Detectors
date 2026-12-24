"""Interactive helper. Run from the folder containing predict.py."""
import sys, subprocess
import pandas as pd

def run(source, output):
    print("python predict.py", source, output)
    subprocess.run([sys.executable, "predict.py",source,output],check=True)
    table = pd.read_csv(output)
    print(table.to_string(index=False))
    return table

def main():
    urls = [input(f"Paste URL {i+1} as text, then Enter: ").strip() for i in range(5)]
    pd.DataFrame({"url":urls}).to_csv("live_urls.csv",index=False)
    first = run("live_urls.csv","live_urls_out.csv")
    subprocess.run([sys.executable,"live.py"],check=True)
    run("live_blocks.csv","live_blocks_out.csv")
    print("State your prediction before you check the change.")
    number = int(input("Choose the URL number (1-5): ")) - 1
    assert 0 <= number < 5
    changed = input("Paste the changed URL: ").strip()
    pd.DataFrame({"url":[changed]}).to_csv("live_change.csv",index=False)
    second = run("live_change.csv","live_change_out.csv")
    print("New minus old score:",second.score.iloc[0]-first.score.iloc[number])

if __name__ == "__main__":
    main()
