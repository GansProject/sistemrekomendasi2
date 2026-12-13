# 🚀 START DASHBOARD

## Langkah-langkah Menjalankan Dashboard

### 1️⃣ Start Backend (Terminal 1)
```bash
cd "C:\Users\AR\Downloads\tugas big data"
python backend_api.py
```

**Tunggu sampai muncul:**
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

**Tunggu sampai:**
```
webpack compiled successfully
```

**Browser otomatis membuka:** http://localhost:3000

---

## ✅ Dashboard Ready!

- **Frontend**: http://localhost:3000
- **Backend**: http://localhost:8000
- **API Docs**: http://localhost:8000/docs

---

## 🛑 Cara Stop

Di **kedua terminal**, tekan: **Ctrl + C**

---

## 🔧 Troubleshooting

### Backend Error "Port 8000 already in use"
```bash
# Windows PowerShell
Get-Process -Id (Get-NetTCPConnection -LocalPort 8000).OwningProcess | Stop-Process -Force
```

### Frontend Error
```bash
cd music-dashboard-frontend
npm install
npm start
```

### "Module not found" Error
```bash
# Backend
pip install fastapi uvicorn pandas numpy scikit-learn

# Frontend
cd music-dashboard-frontend
npm install
```

---

## 📊 Testing Features

1. **Home** - Lihat statistik
2. **Artist** - Search "Beatles" atau "Byrds"
3. **Genre** - Pilih "c-pop" atau "rock"
4. **Custom** - Geser sliders
5. **Analytics** - Lihat charts
6. **Favorites** - Save & export songs

---

## 📁 File Structure

```
tugas big data/
├── backend_api.py          ← Backend API
├── data_loader.py
├── recommender.py
├── data_w_genres.csv       ← Dataset
├── requirements.txt
│
└── music-dashboard-frontend/
    ├── src/
    ├── public/
    └── package.json
```

---

## 💡 Quick Commands

### Backend Only:
```bash
cd "C:\Users\AR\Downloads\tugas big data"
python backend_api.py
```

### Frontend Only:
```bash
cd "C:\Users\AR\Downloads\tugas big data\music-dashboard-frontend"
npm start
```

### Both in One (PowerShell):
```powershell
# Terminal 1
Start-Process powershell -ArgumentList "-NoExit", "-Command", "cd 'C:\Users\AR\Downloads\tugas big data'; python backend_api.py"

# Terminal 2
Start-Process powershell -ArgumentList "-NoExit", "-Command", "cd 'C:\Users\AR\Downloads\tugas big data\music-dashboard-frontend'; npm start"
```

---

**Happy Coding! 🎵✨**
