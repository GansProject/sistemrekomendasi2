# 🚀 Deployment Guide

## Deployment Options

### Option 1: Vercel (Frontend) + Railway (Backend) ⭐ Recommended

#### Deploy Frontend ke Vercel

1. **Sign up di Vercel**: https://vercel.com
2. **Install Vercel CLI**:
   ```bash
   npm install -g vercel
   ```

3. **Build Frontend**:
   ```bash
   cd music-dashboard-frontend
   npm run build
   ```

4. **Deploy**:
   ```bash
   vercel
   ```

5. **Update API URL**:
   Edit `src/services/api.js`:
   ```javascript
   const API_BASE_URL = 'https://your-backend.railway.app/api';
   ```

#### Deploy Backend ke Railway

1. **Sign up di Railway**: https://railway.app
2. **Create New Project** → Deploy from GitHub atau Local
3. **Add Python buildpack**
4. **Set environment variables** (jika ada)
5. **Railway akan auto-detect** `backend_api.py` dan run

Railway URL: `https://your-app.railway.app`

---

### Option 2: Heroku (Full Stack)

#### Backend Setup

1. **Create `Procfile`**:
   ```
   web: uvicorn backend_api:app --host 0.0.0.0 --port $PORT
   ```

2. **Create `runtime.txt`**:
   ```
   python-3.11.0
   ```

3. **Deploy**:
   ```bash
   heroku create music-rec-backend
   git push heroku main
   ```

#### Frontend Setup

```bash
cd music-dashboard-frontend
heroku create music-rec-frontend
git push heroku main
```

---

### Option 3: Render (Both Frontend & Backend)

#### Backend

1. Go to https://render.com
2. New **Web Service**
3. Connect GitHub repo
4. Build Command: `pip install -r requirements.txt`
5. Start Command: `uvicorn backend_api:app --host 0.0.0.0 --port $PORT`

#### Frontend

1. New **Static Site**
2. Build Command: `cd music-dashboard-frontend && npm install && npm run build`
3. Publish Directory: `music-dashboard-frontend/build`

---

### Option 4: Local Network (LAN)

Untuk demo di kampus/lokal:

#### Backend
```bash
# Edit backend_api.py
uvicorn backend_api:app --host 0.0.0.0 --port 8000
```

#### Frontend
```bash
# Edit package.json, add:
"homepage": "http://your-ip:3000"

npm start
```

Akses dari device lain:
- Backend: `http://192.168.x.x:8000`
- Frontend: `http://192.168.x.x:3000`

---

## 📋 Pre-Deployment Checklist

### Backend
- [ ] Update CORS origins untuk production URL
- [ ] Add error logging
- [ ] Optimize dataset loading (cache similarity matrix)
- [ ] Add rate limiting
- [ ] Environment variables untuk sensitive data

### Frontend
- [ ] Update API_BASE_URL ke production
- [ ] Run `npm run build` test
- [ ] Check for console errors
- [ ] Test on different browsers
- [ ] Optimize images (jika ada)

---

## 🔧 Configuration Files

### .env (Backend - Railway/Heroku)
```env
ENVIRONMENT=production
CORS_ORIGINS=https://your-frontend.vercel.app
DATA_PATH=./data_w_genres.csv
```

### .env (Frontend - Vercel)
```env
REACT_APP_API_URL=https://your-backend.railway.app/api
```

---

## 📊 Monitoring

### Free Monitoring Tools
- **Backend Uptime**: https://uptimerobot.com
- **Error Tracking**: https://sentry.io (free tier)
- **Analytics**: Google Analytics atau Vercel Analytics

---

## 💰 Cost Estimation

### Free Tier Options

| Service | Frontend | Backend | Database | Total |
|---------|----------|---------|----------|-------|
| Vercel + Railway | ✅ Free | ✅ Free (500 hrs/month) | - | **$0/month** |
| Render | ✅ Free | ✅ Free (750 hrs/month) | - | **$0/month** |
| Heroku | ❌ Paid | ❌ Paid | - | **~$14/month** |

**Recommendation**: Start with **Vercel + Railway** (completely free!)

---

## 🐛 Common Issues

### CORS Error After Deployment
```python
# backend_api.py - Update origins
origins = [
    "http://localhost:3000",
    "https://your-frontend.vercel.app",  # Add this
]
```

### Build Failed on Vercel
```bash
# Check Node version in package.json
"engines": {
  "node": ">=16.0.0"
}
```

### Railway Python Version
Add `runtime.txt`:
```
python-3.11.0
```

---

## 📱 Progressive Web App (PWA)

Convert to PWA untuk mobile experience:

1. **Create `manifest.json`**:
   ```json
   {
     "name": "Music Recommendation System",
     "short_name": "MusicRec",
     "theme_color": "#1DB954",
     "background_color": "#191414",
     "display": "standalone",
     "start_url": "/"
   }
   ```

2. **Add Service Worker** (Optional)

3. **Test PWA**: Chrome DevTools > Lighthouse > PWA

---

## 🎓 For Academic Presentation

### Demo URLs to Share
```
Frontend: https://music-rec-dashboard.vercel.app
Backend API: https://music-rec-api.railway.app
API Docs: https://music-rec-api.railway.app/docs
```

### QR Code Generator
Create QR code linking to your deployed app:
- https://qr-code-generator.com

---

## 📖 Documentation URLs

After deployment, share:
1. **Dashboard URL** - Main application
2. **API Documentation** - `/docs` endpoint
3. **GitHub Repository** - Source code
4. **README** - Setup instructions

---

## ✅ Post-Deployment Testing

Test these after deployment:
- [ ] Home page loads
- [ ] Artist search works
- [ ] Genre selection works
- [ ] Custom features slider works
- [ ] Analytics charts render
- [ ] Favorites save/load
- [ ] Export CSV/JSON works
- [ ] Mobile responsive

---

**Good luck with deployment! 🚀**

Need help? Check documentation:
- Vercel: https://vercel.com/docs
- Railway: https://docs.railway.app
- Render: https://render.com/docs
