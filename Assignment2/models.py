import torch
from torch import nn
from torch.nn.utils.rnn import pack_padded_sequence


class URLCNN(nn.Module):
    def __init__(self, size):
        super().__init__()
        self.emb = nn.Embedding(size, 32, padding_idx=0)
        self.conv = nn.Conv1d(32, 128, kernel_size=5)
        self.drop = nn.Dropout(0.3)
        self.fc = nn.Linear(128, 1)

    def forward(self, x):
        values = self.emb(x).transpose(1, 2)
        values = self.conv(values).relu()
        values = values.masked_fill(x[:, None, 4:] == 0, 0.0)
        best = values.amax(dim=2)
        return self.fc(self.drop(best)).squeeze(1)


class LogGRU(nn.Module):
    def __init__(self, size):
        super().__init__()
        self.embedding = nn.Embedding(size, 16, padding_idx=0)
        self.gru = nn.GRU(16, 64, batch_first=True)
        self.output = nn.Linear(64, 1)

    def forward(self, x, lengths):
        values = self.embedding(x)
        packed = pack_padded_sequence(values, lengths, batch_first=True, enforce_sorted=False)
        output, hidden = self.gru(packed)
        return self.output(hidden[-1]).squeeze(1)
