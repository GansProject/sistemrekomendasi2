# ⚡ Quick Start Guide

## 🚀 Langkah Cepat Menjalankan Dashboard

### 1️⃣ Start Backend (Terminal 1)
```bash
cd "C:\Users\AR\Downloads\tugas big data"
python backend_api.py
```

**Tunggu sampai muncul**:
```
✅ API ready!
INFO:     Uvicorn running on http://0.0.0.0:8000
```

---

### 2️⃣ Start Frontend (Terminal 2 - Buka terminal baru)
```bash
cd "C:\Users\AR\Downloads\tugas big data\music-dashboard-frontend"
npm start
```

**Browser akan otomatis membuka**: http://localhost:3000

---

## ✅ Selesai!

Dashboard musik sudah siap digunakan! 🎉

### Features yang Bisa Dicoba:

1. **🏠 Home** - Lihat statistik dataset
2. **🎸 Artist** - Cari "The Beatles" atau "Queen"  
3. **💿 Genre** - Pilih genre "rock" atau "pop"
4. **🎛️ Custom** - Geser slider audio features
5. **📊 Analytics** - Lihat charts dan distribusi data

---

## 🛑 Cara Stop

**Terminal 1 & 2**: Tekan `Ctrl + C`

---

## ⚠️ Troubleshooting Cepat

### Port 8000 sudah dipakai?
```bash
# Windows
netstat -ano | findstr :8000
taskkill /PID <PID> /F
```

### React error saat start?
```bash
cd music-dashboard-frontend
npm install
npm start
```

### Backend error?
```bash
pip install fastapi uvicorn pandas numpy scikit-learn
```

---

## 📱 URLs

- **Dashboard**: http://localhost:3000
- **API Docs**: http://localhost:8000/docs
- **Backend Health**: http://localhost:8000/api/dataset-info

---

**Happy Coding! 🎵**
