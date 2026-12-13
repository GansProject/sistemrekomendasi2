# 🎵 Music Recommendation System Dashboard

## Project Title
**Pengembangan Sistem Rekomendasi Musik Berdasarkan Karakteristik Audio dan Preferensi Genre Menggunakan Metode Content-Based Filtering**

## 📋 Overview

Dashboard berbasis React dan FastAPI untuk sistem rekomendasi musik yang menggunakan content-based filtering dengan cosine similarity pada 9 audio features dari dataset Spotify (28,680 lagu, 1,998 genre).

## 🎯 Features

### 1. Home Dashboard 🏠
- **Statistik Dataset**: Total songs, genres, dan artists
- **Top 10 Genres**: Genre paling populer
- **Audio Features Info**: 9 fitur audio yang digunakan dalam sistem rekomendasi

### 2. Artist Recommendations 🎸
- Cari lagu berdasarkan nama artist
- Similarity score untuk setiap rekomendasi
- Detail lagu: nama, artist, tahun, genre

### 3. Genre Explorer 💿
- Browse 1,998 genre yang tersedia
- Filter genre dengan search
- Top 15 lagu per genre
- Audio features preview (energy, danceability, valence)

### 4. Custom Audio Features 🎛️
- Adjust 9 audio features dengan slider:
  - Acousticness, Danceability, Energy
  - Instrumentalness, Liveness, Loudness
  - Speechiness, Tempo, Valence
- Real-time recommendation berdasarkan features custom
- Similarity score untuk setiap hasil

### 5. Analytics Dashboard 📊
- **Genre Statistics**: Total genres, avg/max/min songs per genre
- **Top 15 Genres Chart**: Visualisasi bar chart
- **Feature Distribution**: Line chart distribusi audio features
- **Statistical Summary**: Mean, Std Dev, Range untuk setiap feature

## 🛠️ Tech Stack

### Frontend
- **React 19** - UI framework
- **React Router DOM** - Routing
- **Tailwind CSS 3** - Styling dengan Spotify color palette
- **Chart.js + react-chartjs-2** - Data visualization
- **Axios** - HTTP client

### Backend
- **FastAPI** - REST API framework
- **Uvicorn** - ASGI server
- **Pandas** - Data processing
- **NumPy** - Numerical computing
- **Scikit-learn** - Cosine similarity computation

### Algorithm
- **Content-Based Filtering** menggunakan **Cosine Similarity**
- Features: 9 audio characteristics dari Spotify API

## 📦 Installation

### Prerequisites
- Python 3.8+
- Node.js 16+
- npm atau yarn

### Backend Setup

```bash
# Navigate to project root
cd "tugas big data"

# Install Python dependencies
pip install fastapi uvicorn pandas numpy scikit-learn

# Run backend server
python backend_api.py
```

Backend akan berjalan di: **http://localhost:8000**

### Frontend Setup

```bash
# Navigate to frontend folder
cd music-dashboard-frontend

# Install dependencies
npm install

# Start development server
npm start
```

Frontend akan berjalan di: **http://localhost:3000**

## 🚀 Usage

1. **Start Backend** (Terminal 1):
   ```bash
   python backend_api.py
   ```

2. **Start Frontend** (Terminal 2):
   ```bash
   cd music-dashboard-frontend
   npm start
   ```

3. **Open Browser**:
   - Buka http://localhost:3000
   - Dashboard akan otomatis terbuka

## 📁 Project Structure

```
tugas big data/
├── backend_api.py              # FastAPI REST API
├── data_loader.py              # Dataset loader & preprocessing
├── recommender.py              # Music recommendation engine
├── data_w_genres.csv           # Dataset Spotify (28,680 songs)
│
├── music-dashboard-frontend/   # React Frontend
│   ├── public/
│   ├── src/
│   │   ├── components/
│   │   │   └── Navigation.jsx  # Sidebar navigation
│   │   ├── pages/
│   │   │   ├── Home.jsx                    # Home dashboard
│   │   │   ├── ArtistRecommendations.jsx   # Artist search
│   │   │   ├── GenreExplorer.jsx           # Genre browser
│   │   │   ├── CustomFeatures.jsx          # Custom features
│   │   │   └── Analytics.jsx               # Analytics & charts
│   │   ├── services/
│   │   │   └── api.js          # API service layer
│   │   ├── App.js              # Main app with routing
│   │   └── index.css           # Tailwind CSS config
│   ├── tailwind.config.js      # Tailwind configuration
│   └── package.json            # NPM dependencies
│
└── requirements.txt            # Python dependencies
```

## 🎨 Design System

### Color Palette (Spotify-inspired)
- **Primary Green**: `#1DB954`
- **Black**: `#191414`
- **Dark Gray**: `#121212`
- **Gray**: `#282828`
- **Light Gray**: `#B3B3B3`
- **White**: `#FFFFFF`

### Typography
- Font: System fonts (Segoe UI, Roboto, sans-serif)
- Responsive sizing dengan Tailwind classes

## 🔗 API Endpoints

### Dataset Info
```
GET /api/dataset-info
Response: { total_songs, total_genres, total_artists, audio_features }
```

### Genre Operations
```
GET /api/genres
GET /api/top-genres?limit=20
```

### Recommendations
```
GET  /api/recommend/artist/{artist_name}
GET  /api/recommend/genre/{genre}?limit=10
POST /api/recommend/features
     Body: { acousticness, danceability, energy, ... }
```

### Analytics
```
GET /api/analytics/genre-stats
GET /api/analytics/feature-distribution/{feature}
```

## 📊 Dataset Information

- **Source**: Spotify Dataset
- **Total Songs**: 28,680
- **Total Genres**: 1,998
- **Total Artists**: ~16,000+

### Audio Features (9)
1. **Acousticness** (0-1): Tingkat akustik
2. **Danceability** (0-1): Cocok untuk dancing
3. **Energy** (0-1): Intensitas dan aktivitas
4. **Instrumentalness** (0-1): Jumlah vokal
5. **Liveness** (0-1): Kehadiran audience
6. **Loudness** (-60 to 0 dB): Volume
7. **Speechiness** (0-1): Kehadiran spoken words
8. **Tempo** (BPM): Kecepatan lagu
9. **Valence** (0-1): Positivity musik

## 🧪 Testing

### Test Artist Recommendations
```
Artist: "The Beatles"
Artist: "Queen"
Artist: "Coldplay"
```

### Test Genres
```
Genre: "rock"
Genre: "pop"
Genre: "jazz"
```

## 🐛 Troubleshooting

### Backend tidak bisa start
```bash
# Check if port 8000 is used
netstat -ano | findstr :8000

# Kill process if needed (Windows)
taskkill /PID <PID> /F
```

### Frontend tidak bisa start
```bash
# Clear node_modules and reinstall
rm -rf node_modules package-lock.json
npm install
```

### CORS Error
Backend sudah configure CORS untuk http://localhost:3000. Pastikan frontend running di port tersebut.

## 📈 Performance

- **Dataset Loading**: ~2-3 seconds
- **Similarity Matrix Build**: ~5-10 seconds (28,680 x 28,680)
- **API Response Time**: <100ms untuk recommendations
- **Frontend Load Time**: ~2-3 seconds (initial)

## 🎓 Academic Use

Project ini dibuat untuk:
- **Mata Kuliah**: Big Data
- **Topik**: Sistem Rekomendasi Musik
- **Metode**: Content-Based Filtering dengan Cosine Similarity
- **Tools**: React, FastAPI, Pandas, Scikit-learn

## 📝 Future Improvements

1. ✨ User authentication & profiles
2. 💾 Save favorites to database
3. 📥 Export recommendations to CSV/JSON
4. 🔄 Real-time collaborative filtering
5. 🌐 Deploy to production (Vercel + Railway)
6. 📱 Progressive Web App (PWA)
7. 🎵 Audio preview integration with Spotify API

## 👨‍💻 Development

### Add New Feature
1. Backend: Add endpoint in `backend_api.py`
2. Frontend: Add API call in `src/services/api.js`
3. UI: Create component in `src/pages/`
4. Route: Add route in `src/App.js`

### Customize Styling
Edit `tailwind.config.js` untuk ubah color palette atau typography.

## 📄 License

Academic project - For educational purposes only.

## 🙏 Acknowledgments

- Dataset: Spotify Web API
- UI Inspiration: Spotify Design System
- Icons: Emoji (Unicode)

---

**Made with ❤️ for Big Data Course**

Dashboard URL: http://localhost:3000  
API Documentation: http://localhost:8000/docs
