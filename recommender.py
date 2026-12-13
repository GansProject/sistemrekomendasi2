"""Rekomendasi content-based. Similarity dihitung per query (hemat memori)."""
import numpy as np
from sklearn.metrics.pairwise import cosine_similarity


class MusicRecommender:
    def __init__(self, loader):
        self.df, self.X = loader.df, loader.X

    def search(self, q, limit=20):
        m = self.df['title'].str.contains(q, case=False, na=False) | \
            self.df['artist'].str.contains(q, case=False, na=False)
        return self.df[m].head(limit)[['title', 'artist', 'tipe']].reset_index()

    def recommend(self, idx, n=10, tipe=None):
        sims = cosine_similarity(self.X[idx:idx + 1], self.X)[0]
        sims[idx] = -2
        if tipe in ('daerah', 'pop'):
            sims[(self.df['tipe'] != tipe).values] = -2  # filter SEBELUM top-n
        top = np.argsort(-sims)[:n]
        out = self.df.iloc[top][['title', 'artist', 'tipe', 'url']].copy()
        out['similarity'] = sims[top].round(4)
        return out
