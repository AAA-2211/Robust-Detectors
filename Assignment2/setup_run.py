from models import *
import os
DATA = Path(os.environ.get('A2_DATA', 'data'))
OUT = Path('results')
MODELS = Path('checkpoints')
for folder in [OUT, MODELS]:
    folder.mkdir(exist_ok=True)

def urls():
    a = pd.read_csv(DATA/'PhiUSIIL_Phishing_URL_Dataset.csv',usecols=['URL','Domain','label'])
    a['y'] = 1 - a['label']
    assert not a.isna().any().any()
    g = a.Domain
    tr, rest = next(GroupShuffleSplit(n_splits=1,test_size=.30,random_state=42).split(a,groups=g))
    v, t = next(GroupShuffleSplit(n_splits=1,test_size=.50,random_state=42).split(rest,groups=g.iloc[rest]))
    return a, tr, rest[v], rest[t]

def logs():
    a = pd.read_csv(DATA/'Event_traces.csv',usecols=['BlockId','Features'])
    labels = pd.read_csv(DATA/'anomaly_label.csv')
    a = a.merge(labels,on='BlockId',validate='one_to_one')
    assert len(a)==len(labels) and set(a.Label)=={'Normal','Anomaly'}
    a['y'] = (a.Label == 'Anomaly').astype(int)
    sample, _ = train_test_split(a,train_size=150000,stratify=a.y,random_state=42)
    a = sample.reset_index(drop=True)
    a['events'] = a.Features.str.strip('[]').str.replace(',', ' ',regex=False)
    tr, rest = train_test_split(a.index.to_numpy(),test_size=.30,stratify=a.y,random_state=42)
    va, te = train_test_split(rest,test_size=.50,stratify=a.y.iloc[rest],random_state=42)
    return a, tr, va, te

def represent(rows, tr):
    vocab = sorted({token for i in tr for token in rows[i]})
    vocab = {token:i+2 for i,token in enumerate(vocab)}
    L = int(np.ceil(np.percentile([len(rows[i]) for i in tr],95)))
    print('Vocabulary including PAD and UNK', len(vocab)+2,'L',L,flush=True)
    return vocab, L, encode(rows, vocab, L)


def capture(path):
    from IPython.display import Image, display
    display(Image(filename=str(path),width=820))
