"""Network definitions and inference helpers used by Part 3."""
import torch
from torch import nn
from torch.nn.utils.rnn import pack_padded_sequence
import pandas as pd

torch.set_num_threads(4)

def encode(rows, vocab, L):
    x = torch.zeros((len(rows), L), dtype=torch.long)
    for i, row in enumerate(rows):
        ids = [vocab.get(token, 1) for token in row[:L]]
        if not ids:
            raise ValueError("Empty input")
        x[i, :len(ids)] = torch.tensor(ids)
    return x

class CNN(nn.Module):
    def __init__(self, size, kernel=5):
        super().__init__()
        self.emb = nn.Embedding(size, 32, padding_idx=0)
        self.conv = nn.Conv1d(32, 128, kernel)
        self.drop = nn.Dropout(0.3)
        self.fc = nn.Linear(128, 1)

    def forward(self, x):
        z = self.emb(x).transpose(1, 2)
        z = self.conv(z).relu().amax(dim=2)
        return self.fc(self.drop(z)).squeeze(1)

class GRU(nn.Module):
    def __init__(self, size):
        super().__init__()
        self.emb = nn.Embedding(size, 16, padding_idx=0)
        self.gru = nn.GRU(16, 64, batch_first=True)
        self.fc = nn.Linear(64, 1)

    def forward(self, x):
        lengths = (x != 0).sum(1).cpu()
        packed = pack_padded_sequence(self.emb(x), lengths,
                                      batch_first=True, enforce_sorted=False)
        _, hidden = self.gru(packed)
        return self.fc(hidden[-1]).squeeze(1)

@torch.no_grad()
def scores(net, x):
    net.eval()
    return torch.cat([net(batch).sigmoid() for batch in x.split(512)]).numpy()
