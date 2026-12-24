from pathlib import Path
import time, json, random
import pandas as pd
import numpy as np
import torch
from torch import nn
from torch.nn.utils.rnn import pack_padded_sequence
from sklearn.metrics import (average_precision_score as AP, precision_recall_curve,
                             confusion_matrix)
from sklearn.model_selection import train_test_split, GroupShuffleSplit

SEED = 42
torch.set_num_threads(4)
def reset():
    random.seed(SEED)
    torch.manual_seed(SEED)
    np.random.seed(SEED)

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

def threshold(y, p):
    precision, recall, cuts = precision_recall_curve(y, p)
    f1 = 2 * precision * recall / (precision + recall + 1e-12)
    return float(cuts[f1[:-1].argmax()])

def metrics(y, p, t):
    tn, fp, fn, tp = map(int, confusion_matrix(y, p >= t, labels=[0,1]).ravel())
    return dict(AP=float(AP(y,p)), F1=2*tp/max(1,2*tp+fp+fn),
                precision=tp/max(1,tp+fp), recall=tp/max(1,tp+fn),
                FPR=fp/max(1,fp+tn), TN=tn, FP=fp, FN=fn, TP=tp, cut=t)

def train(net, x, y, train_ids, val_ids, patience=2):
    target = torch.tensor(y, dtype=torch.float32)
    ratio = (y[train_ids] == 0).sum() / y[train_ids].sum()
    loss_fn = nn.BCEWithLogitsLoss(pos_weight=torch.tensor(float(ratio)))
    optimizer = torch.optim.Adam(net.parameters(), lr=0.001)
    history, best_ap, stale = [], -1, 0
    for epoch in range(1, 11):
        start = time.time()
        net.train()
        total = 0
        for ids in torch.tensor(np.random.permutation(train_ids)).split(256):
            optimizer.zero_grad()
            loss = loss_fn(net(x[ids]), target[ids])
            loss.backward()
            optimizer.step()
            total += loss.item() * len(ids)
        val_ap = float(AP(y[val_ids], scores(net, x[val_ids])))
        history.append([epoch, total / len(train_ids), val_ap])
        print("Epoch %2d  loss %.6f  val AP %.7f" % tuple(history[-1]), flush=True)
        if val_ap > best_ap:
            best_ap, best_epoch, stale = val_ap, epoch, 0
            best = {k: v.clone() for k, v in net.state_dict().items()}
        else:
            stale += 1
            if stale >= patience:
                break
    net.load_state_dict(best)
    print("Restored epoch", best_epoch)
    return history

