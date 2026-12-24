"""Offline inference. All URLs are strings. No network requests."""
import argparse
from pathlib import Path
from models import CNN, GRU, torch, pd, encode, scores

ROOT = Path(__file__).resolve().parent

def predict(frame):
    kinds = [k for k in ('url','events') if k in frame]
    if len(kinds) != 1:
        raise ValueError("Provide exactly one column named url or events")
    key = kinds[0]
    if frame.empty or frame[key].isna().any():
        raise ValueError('Expected non-empty rows')
    rows = frame[key].tolist()
    if key == 'url':
        kind, cls = 'cnn', CNN
    else:
        kind, cls = 'gru', GRU
        rows = [s.strip().strip('[]').replace(',', ' ').split() for s in rows]
    saved = torch.load(ROOT/'checkpoints'/(kind+'.pt'),
                       map_location='cpu', weights_only=True)
    x = encode(rows, saved['vocab'], saved['L'])
    net = cls(len(saved['vocab']) + 2)
    net.load_state_dict(saved['weights'])
    result = frame.copy()
    result['score'] = scores(net, x)
    result['alert'] = (result['score'] >= saved['threshold']).astype(int)
    print(kind.upper(), 'threshold', round(saved['threshold'],7),
          'rows',len(frame),'alerts',int(result.alert.sum()))
    return result

if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('source')
    parser.add_argument('destination')
    args = parser.parse_args()
    if Path(args.source).resolve() == Path(args.destination).resolve():
        raise ValueError("Use a different output file")
    frame = pd.read_csv(args.source,dtype=str,keep_default_na=False)
    predict(frame).to_csv(args.destination,index=False)

