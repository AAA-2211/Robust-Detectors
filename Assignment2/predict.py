import sys
from pathlib import Path
import pandas as pds
import torch
from models import URLCNN, LogGRU


def predict(input_file, output_file):
    data = pds.read_csv(input_file, dtype=str, keep_default_na=False)
    folder = Path(__file__).parent / "checkpoints"

    if ("url" in data) == ("events" in data):
        raise ValueError("Use one column named url or events.")
    if "score" in data or "alert" in data:
        raise ValueError("Use the original file without score and alert.")

    if "url" in data:
        column = "url"
        name = "CNN"
        saved = torch.load(folder / "cnn.pt", map_location="cpu", weights_only=True)
        model = URLCNN(len(saved["vocab"]) + 2)
        model.load_state_dict(saved["weights"])
        limit = saved["L"]
    else:
        column = "events"
        name = "GRU"
        saved = torch.load(folder / "gru.pt", map_location="cpu", weights_only=True)
        model = LogGRU(len(saved["vocab"]) + 2)
        model.load_state_dict(saved["state_dict"])
        limit = saved["max_len"]

    vocab = saved["vocab"]
    threshold = saved["threshold"]
    model.eval()
    scores = []

    for start in range(0, len(data), 256):
        batch = data[column].iloc[start:start + 256]
        x = torch.zeros((len(batch), limit), dtype=torch.long)
        lengths = []

        for i, text in enumerate(batch):
            if column == "url":
                items = list(text)
            else:
                text = text.strip("[] ").replace(",", " ")
                items = text.split()

            if not text.strip() or not items:
                raise ValueError("Empty input in data row " + str(start + i + 1))

            items = items[:limit]
            lengths.append(len(items))
            for j, item in enumerate(items):
                x[i, j] = vocab.get(item, 1)

        with torch.no_grad():
            if column == "url":
                output = model(x)
            else:
                output = model(x, torch.tensor(lengths))
            scores.extend(torch.sigmoid(output).tolist())

    data["score"] = scores
    data["alert"] = (data["score"] >= threshold).astype(int)
    data.to_csv(output_file, index=False)

    print("We checked", len(data), "rows with", name)
    print("Validation threshold:", round(threshold, 6))
    print("Alerts:", data["alert"].sum())


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit("Use python predict.py input.csv output.csv")
    predict(sys.argv[1], sys.argv[2])
