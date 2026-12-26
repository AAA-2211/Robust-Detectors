import os
import re
from pathlib import Path
import sys
import pandas as pds

seed = int(sys.argv[1])

folder = Path(os.environ.get("HDFS_DATA_DIR", "data/HDFS_v1/preprocessed"))
source = folder / "Event_traces.csv"
if not source.is_file():
    source = Path("Event_traces.csv")

if source.is_file():
    blocks = pds.read_csv("part2_logs/block_split.csv")
    test = blocks[blocks["split"] == "test"]
    selected = test.sample(3, random_state=seed)

    traces = pds.read_csv(source, usecols=["BlockId", "Features"])
    rows = selected.merge(traces, on="BlockId", validate="one_to_one")
    assert len(rows) == 3, "The event traces must match the saved split."
    rows["events"] = rows["Features"].str.upper().str.findall(r"\bE\d+\b").str.join(" ")
    assert rows["events"].str.len().gt(0).all(), "Missing event IDs."
    print("We sampled from", len(test), "test blocks.")
else:
    test = pds.read_csv("results/logs_test20.csv")
    rows = test.sample(3, random_state=seed)
    print("Demo only. We sampled from the 20 saved test blocks.")

assert len(rows) == 3
rows[["BlockId", "events", "label"]].to_csv("live_logs.csv", index=False)
print("We saved three blocks in live_logs.csv")
