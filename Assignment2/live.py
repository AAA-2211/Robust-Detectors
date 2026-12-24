"""Select three HDFS test blocks without retraining or opening any URL."""
from setup_run import *
import argparse
from predict import predict

def choose(n, seed=None):
    manifest = pd.read_csv(OUT/'l_manifest.csv.gz')
    pool = manifest.loc[manifest.split=='test',['BlockId']]
    picked = pool.sample(n, random_state=seed)
    traces = pd.read_csv(DATA/'Event_traces.csv',usecols=['BlockId','Features'])
    batch = picked.merge(traces,on='BlockId',validate='one_to_one')
    assert len(batch)==n
    batch['events'] = batch.Features.str.strip('[]').str.replace(',', ' ',regex=False)
    return batch[['BlockId','events']]

if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--seed', type=int)
    args = parser.parse_args()
    choose(3,args.seed).to_csv('live_blocks.csv',index=False)
    print("Saved three random test blocks in live_blocks.csv")
