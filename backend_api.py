"""FastAPI: Mode 1 (Big Data / rekomendasi) dan Mode 2 (Penggalian Data)."""
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
import uvicorn
from data_loader import SongLoader
from recommender import MusicRecommender
from mining import compare

app = FastAPI(title='Musik Indonesia API', version='3.0.0')
app.add_middleware(CORSMiddleware, allow_origins=['http://localhost:3000', 'http://localhost:5173'],
                   allow_methods=['*'], allow_headers=['*'])

loader = SongLoader()
rec = MusicRecommender(loader)


@app.get('/api/dataset-info')
def info():
    df = loader.df
    return {'total_songs': len(df), 'per_tipe': df['tipe'].value_counts().to_dict(),
            'features': loader.features,
            'mean_per_tipe': df.groupby('tipe')[loader.features].mean().round(3).to_dict('index')}


@app.get('/api/songs')
def songs(q: str = ''):
    return {'songs': rec.search(q).to_dict('records')}


@app.get('/api/recommend/{idx}')
def recommend(idx: int, n: int = 10, tipe: str | None = None):
    if not 0 <= idx < len(loader.df):
        raise HTTPException(404, 'Indeks lagu tidak ada')
    return {'recommendations': rec.recommend(idx, n, tipe).to_dict('records')}


@app.get('/api/mining/compare')
def mining(k: int = 5, seed: int = 42):
    try:
        return compare(loader, k, seed)
    except ValueError as e:
        raise HTTPException(400, str(e))


if __name__ == '__main__':
    uvicorn.run(app, host='0.0.0.0', port=8000)
