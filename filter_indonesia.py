"""Saring lagu Indonesia dari satu atau banyak dataset Spotify (CSV) di data/raw/.

Mendukung format:
  - Kaggle 114K (dataset.csv)   : track_id, track_name, artists "A;B"
  - Kaggle 1.2M songs           : id, name, artists "['A', 'B']"
  - songs.csv (id, name, artists '["A"]', niche_genres) : disaring juga lewat tag genre
  - Kaggle 1921-2020 (data.csv) : id, name, artists "['A', 'B']"
Artis dicocokkan (nama persis, tanpa beda huruf besar/kecil) dengan data/artis_indonesia.txt.
Jalankan: python filter_indonesia.py    -> data/lagu_indonesia.csv
"""
import ast, glob, os
import pandas as pd

FEAT = ['danceability', 'energy', 'valence', 'acousticness', 'speechiness', 'tempo']
norm = lambda s: str(s).replace('’', "'").strip().lower()
INDO = {norm(l) for l in open('data/artis_indonesia.txt', encoding='utf-8') if l.strip()}


def split_artists(v):
    v = str(v)
    if v.startswith('['):
        try:
            return [str(x) for x in ast.literal_eval(v)]
        except Exception:
            pass
    return v.split(';')


def pick(cols, *opts):
    return next((o for o in opts if o in cols), None)


frames = []
for path in glob.glob('data/raw/*.csv'):
    cols = [c for c in pd.read_csv(path, nrows=0).columns if c != 'lyrics']  # lirik tidak dibutuhkan, hemat memori
    for ch in pd.read_csv(path, usecols=cols, chunksize=200_000, low_memory=False):
        c = set(ch.columns)
        tid, ttl = pick(c, 'track_id', 'id'), pick(c, 'track_name', 'name')
        if not (tid and ttl and 'artists' in c and all(f in c for f in FEAT)):
            print('Lewati (kolom tidak cocok):', path); break
        ch = ch[ch['artists'].notna()]
        hit = ch['artists'].map(lambda v: any(norm(a) in INDO for a in split_artists(v)))
        if 'niche_genres' in c:  # tag genre Spotify: 'indonesian pop', 'indorock', dst.
            hit |= ch['niche_genres'].fillna('').str.lower().str.contains('indonesia|indorock', regex=True)
        x = ch[hit]
        if len(x):
            frames.append(pd.DataFrame({
                'title': x[ttl], 'artist': x['artists'].map(lambda v: ', '.join(split_artists(v))), 'tipe': 'pop',
                **{f: x[f] for f in FEAT},
                'popularity': x['popularity'] if 'popularity' in x else 0,
                'year': x['year'] if 'year' in x else None,
                'url': 'https://open.spotify.com/track/' + x[tid].astype(str), '_id': x[tid]}))
    print('Selesai membaca', os.path.basename(path))

df = pd.concat(frames).dropna(subset=FEAT)
df['_k'] = df['title'].str.lower().str.replace(r'\s*[-(].*$', '', regex=True).str.strip()
df = (df.sort_values('popularity', ascending=False)
        .drop_duplicates('_id').drop_duplicates(['artist', '_k']).drop(columns=['_id', '_k']))
df.to_csv('data/lagu_indonesia.csv', index=False)
print(f'\nTOTAL: {len(df)} lagu dari {df.artist.nunique()} artis -> data/lagu_indonesia.csv')
print(df.artist.value_counts().head(10).to_string())
