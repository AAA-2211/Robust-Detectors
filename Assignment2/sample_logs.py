import os
import sys
import pandas as pds

seed = int(sys.argv[1])

if os.path.exists("Event_traces.csv"):
    blocks = pds.read_csv("part2_logs/block_split.csv")
    test = blocks[blocks["split"] == "test"]
    selected = test.sample(3, random_state=seed)

    traces = pds.read_csv("Event_traces.csv", usecols=["BlockId", "Features"])
    rows = selected.merge(traces, on="BlockId", validate="one_to_one")
    rows["events"] = rows["Features"].str.strip("[]").str.replace(",", " ")
    print("We sampled from", len(test), "test blocks.")
else:
    test = pds.read_csv("results/logs_test20.csv")
    rows = test.sample(3, random_state=seed)
    print("Demo only. We sampled from the 20 saved test blocks.")

assert len(rows) == 3
rows[["BlockId", "events", "label"]].to_csv("live_logs.csv", index=False)
print("We saved three blocks in live_logs.csv")
