"""Loader dataset lagu Indonesia (daerah + pop).

Skema CSV (data/lagu_indonesia.csv):
  title, artist, tipe (daerah|pop), danceability, energy, valence,
  acousticness, speechiness, tempo, [url]
"""
from urllib.parse import quote
import pandas as pd
from sklearn.preprocessing import StandardScaler

FEATURES = ['danceability', 'energy', 'valence', 'acousticness', 'speechiness', 'tempo']


def _link(row):
    if isinstance(row.get('url'), str) and row['url'].startswith('http'):
        return row['url']
    if row['tipe'] == 'daerah':
        return 'https://www.youtube.com/results?search_query=' + quote(f"{row['title']} lagu daerah {row['artist']}")
    return 'https://open.spotify.com/search/' + quote(f"{row['title']} {row['artist']}")


class SongLoader:
    def __init__(self, path='data/lagu_indonesia.csv'):
        df = pd.read_csv(path)
        df.columns = [c.strip().lower() for c in df.columns]
        miss = [c for c in ['title', 'artist', 'tipe', *FEATURES] if c not in df.columns]
        if miss:
            raise ValueError(f'Kolom belum ada di CSV: {miss}')
        if 'url' not in df.columns:
            df['url'] = ''
        df['tipe'] = df['tipe'].astype(str).str.strip().str.lower()
        df = (df[df['tipe'].isin(['daerah', 'pop'])]
              .dropna(subset=['title', *FEATURES])
              .drop_duplicates(['title', 'artist'])
              .reset_index(drop=True))
        df['url'] = df.apply(_link, axis=1)
        self.df = df
        self.features = FEATURES
        self.X = StandardScaler().fit_transform(df[FEATURES])
        print(f'Dataset dimuat: {len(df)} lagu ({(df.tipe == "daerah").sum()} daerah, {(df.tipe == "pop").sum()} pop)')
