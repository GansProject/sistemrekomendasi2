"""Penggalian data: bandingkan k-NN vs Gaussian Naive Bayes (klasifikasi tipe lagu)."""
import time
import numpy as np
from sklearn.model_selection import train_test_split, cross_val_score, StratifiedKFold
from sklearn.neighbors import KNeighborsClassifier
from sklearn.naive_bayes import GaussianNB
from sklearn.metrics import accuracy_score, precision_recall_fscore_support, confusion_matrix


def compare(loader, k=5, seed=42):
    X, y = loader.X, (loader.df['tipe'] == 'daerah').astype(int).values
    if min(np.bincount(y)) < 5:
        raise ValueError('Tiap tipe minimal 5 lagu untuk dibandingkan.')
    Xtr, Xte, ytr, yte = train_test_split(X, y, test_size=0.3, stratify=y, random_state=seed)
    cv = StratifiedKFold(5, shuffle=True, random_state=seed)
    models = {f'k-NN (k={k})': KNeighborsClassifier(n_neighbors=k), 'Gaussian Naive Bayes': GaussianNB()}
    res = {}
    for name, m in models.items():
        t0 = time.perf_counter()
        pred = m.fit(Xtr, ytr).predict(Xte)
        ms = (time.perf_counter() - t0) * 1000
        p, r, f, _ = precision_recall_fscore_support(yte, pred, pos_label=1, average='binary', zero_division=0)
        cvs = cross_val_score(m, X, y, cv=cv)
        tn, fp, fn, tp = confusion_matrix(yte, pred, labels=[0, 1]).ravel()
        res[name] = dict(accuracy=accuracy_score(yte, pred), precision=p, recall=r, f1=f,
                         cv_mean=cvs.mean(), cv_std=cvs.std(), time_ms=ms,
                         confusion=dict(tp=int(tp), fn=int(fn), fp=int(fp), tn=int(tn)))
    res['terbaik_f1'] = max((n for n in res), key=lambda n: res[n]['f1'])
    res['n_uji'] = len(yte)
    return res
