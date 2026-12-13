# 🎵 Sistem Rekomendasi Musik Spotify

Aplikasi rekomendasi musik berbasis **Spotify Dataset** menggunakan Streamlit dan Machine Learning.

## 📊 Dataset

Dataset dari Spotify dengan fitur audio lengkap:
- `data_w_genres.csv` - Dataset utama dengan genre (170k+ songs)
- `data_by_genres.csv` - Aggregasi by genre
- `data_by_artist.csv` - Aggregasi by artist
- `data_by_year.csv` - Aggregasi by year

### Fitur Audio Spotify
- **Acousticness**: Tingkat akustik
- **Danceability**: Seberapa cocok untuk dancing
- **Energy**: Intensitas energi
- **Instrumentalness**: Level instrumental
- **Liveness**: Indikator live performance
- **Loudness**: Kekuatan suara (dB)
- **Speechiness**: Level vokal/speech
- **Tempo**: BPM
- **Valence**: Mood positivity
- **Popularity**: Skor popularitas
- **Key & Mode**: Musical key dan mode

## 🚀 Quick Start

### 1. Install Dependencies
```bash
pip install -r requirements.txt
```

### 2. Run Streamlit App
```bash
streamlit run app.py
```

## 🎯 Fitur Aplikasi

1. **Genre-based Recommendation**
   - Filter berdasarkan genre musik
   - Top songs per genre

2. **Audio Features Similarity**
   - Content-based filtering
   - Cosine similarity untuk audio features

3. **Artist Recommendation**
   - Rekomendasi berdasarkan artist favorit

4. **Year/Era-based**
   - Eksplorasi musik berdasarkan tahun

## 🛠️ Teknologi

- **Streamlit**: Web framework
- **Pandas**: Data processing
- **Scikit-learn**: Machine learning (cosine similarity, normalization)
- **Plotly**: Visualisasi interaktif

## 📁 Struktur Project

```
├── app.py                    # Main Streamlit application
├── data_loader.py           # Dataset loading utilities
├── recommender.py           # Recommendation engine
├── requirements.txt         # Python dependencies
├── data_w_genres.csv       # Main dataset
└── README.md               # Documentation
```

## 🔄 Workflow

1. **Load Data** → Baca dataset Spotify
2. **Preprocessing** → Normalisasi audio features
3. **Build Model** → Cosine similarity matrix
4. **Recommendation** → Generate recommendations
5. **Visualize** → Tampilkan hasil dengan Plotly

---

Built with ❤️ using Spotify Dataset
