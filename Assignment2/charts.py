import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

def histogram(a, path):
    fig, ax = plt.subplots(figsize=(8,3.2),layout="constrained")
    for label, name, color in [(0,"Legitimate","#15445b"), (1,"Phishing","#bf5014")]:
        lengths = a.URL[a.y==label].str.len().clip(upper=150)
        ax.hist(lengths, bins=np.arange(0,156,5),histtype='step',lw=2,label=name,color=color)
    ax.set(xlabel="URL length in characters (150+ grouped)",ylabel="Number of URLs")
    ax.legend(frameon=False)
    fig.savefig(path,dpi=180)
    plt.close(fig)

def curves(h, name, path):
    fig, axes = plt.subplots(1,2,figsize=(9,3),layout="constrained")
    e,loss,ap = np.array(h).T
    for ax,values,title,color in zip(axes,[loss,ap],['Train loss','Validation AP'],['#15445b','#b34912']):
        ax.plot(e,values,'o-',color=color,lw=2,ms=4)
        ax.set(title=name+'  /  '+title,xlabel='Epoch',xticks=e)
        ax.ticklabel_format(axis="y",useOffset=False,style="plain")
        ax.grid(axis='y',alpha=.25)
    axes[1].axvline(e[ap.argmax()],color='#333333',ls='--',lw=1)
    fig.savefig(path,dpi=180)
    plt.close(fig)
