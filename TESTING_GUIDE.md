# 🧪 Testing Guide

## Manual Testing Checklist

### ✅ Home Dashboard

#### Test Cases
- [ ] Page loads successfully
- [ ] Statistics cards show correct data (28,680 songs, 1,998 genres)
- [ ] Top 10 genres display correctly
- [ ] All navigation cards are clickable
- [ ] Audio features section displays all 9 features
- [ ] Responsive on mobile (< 768px)

#### Sample Output
```
Songs: 28,680
Genres: 1,998
Artists: ~16,000
```

---

### 🎸 Artist Recommendations

#### Test Cases
- [ ] Search input accepts text
- [ ] Search button triggers API call
- [ ] Loading spinner appears during search
- [ ] Results display with similarity scores
- [ ] Export CSV button works
- [ ] Export JSON button works
- [ ] Save to favorites button works
- [ ] Error message shows for invalid artist

#### Test Data
```
✅ Valid Artists:
- "The Beatles"
- "Queen"
- "Coldplay"
- "Taylor Swift"
- "Ed Sheeran"

❌ Invalid (Test Error Handling):
- "XYZABC123"
- ""
- "12345"
```

#### Expected Results
```json
{
  "recommendations": [
    {
      "name": "Song Name",
      "artists": "Artist Name",
      "year": 1998,
      "similarity": 0.95,
      "genre": "rock"
    }
  ]
}
```

---

### 💿 Genre Explorer

#### Test Cases
- [ ] All 1,998 genres load
- [ ] Search filter works
- [ ] Clicking genre loads recommendations
- [ ] Loading state appears
- [ ] Top 15 songs display per genre
- [ ] Audio features show correctly (energy, dance, valence)
- [ ] Scrollbar works in genre list

#### Test Data
```
Popular Genres:
- pop
- rock
- jazz
- classical
- hip hop
- electronic

Edge Cases:
- "a" (search - should show many results)
- "zzz" (search - should show no results)
```

---

### 🎛️ Custom Audio Features

#### Test Cases
- [ ] All 9 sliders work smoothly
- [ ] Slider values update in real-time
- [ ] Reset button resets to default (0.5)
- [ ] Get Recommendations button triggers API
- [ ] Results display with similarity scores
- [ ] Loading spinner works
- [ ] Save to favorites works from results

#### Test Configurations

**Happy Song** (High Energy, High Valence):
```
acousticness: 0.2
danceability: 0.8
energy: 0.9
instrumentalness: 0.1
liveness: 0.3
loudness: -5
speechiness: 0.1
tempo: 140
valence: 0.9
```

**Sad Song** (Low Energy, Low Valence):
```
acousticness: 0.7
danceability: 0.3
energy: 0.2
instrumentalness: 0.4
liveness: 0.1
loudness: -20
speechiness: 0.05
tempo: 80
valence: 0.2
```

**Instrumental** (High Instrumentalness):
```
acousticness: 0.5
danceability: 0.5
energy: 0.6
instrumentalness: 0.9
liveness: 0.2
loudness: -10
speechiness: 0.0
tempo: 120
valence: 0.5
```

---

### 📊 Analytics Dashboard

#### Test Cases
- [ ] All 4 summary cards display
- [ ] Top 15 genres bar chart renders
- [ ] Feature distribution line chart renders
- [ ] Feature selector dropdown works
- [ ] Switching features updates chart
- [ ] Statistical measures show (mean, std, range)
- [ ] Charts are responsive

#### Test Feature Selection
```
Test Each Feature:
1. acousticness
2. danceability
3. energy
4. instrumentalness
5. liveness
6. speechiness
7. valence
```

---

### ⭐ Favorites

#### Test Cases
- [ ] Empty state shows when no favorites
- [ ] "Find Songs" link navigates to artist page
- [ ] Saved songs display correctly
- [ ] Count shows "X songs saved"
- [ ] Export CSV works
- [ ] Export JSON works
- [ ] Remove button deletes item
- [ ] Clear All button clears favorites
- [ ] Confirmation dialog appears for Clear All
- [ ] Data persists after page reload

#### Test Flow
1. Go to Artist Recommendations
2. Search "The Beatles"
3. Save 3 songs to favorites
4. Navigate to Favorites page
5. Verify 3 songs appear
6. Refresh page → songs still there
7. Export to CSV
8. Remove 1 song
9. Clear all
10. Verify empty state appears

---

### 🔄 Navigation

#### Test Cases
- [ ] All 6 navigation links work
- [ ] Active page highlighted in sidebar
- [ ] Mobile hamburger menu works
- [ ] Mobile menu closes after navigation
- [ ] Logo links to home
- [ ] Desktop sidebar sticky positioning

#### Mobile Testing (< 768px)
- [ ] Hamburger icon visible
- [ ] Menu opens on click
- [ ] Menu overlays content
- [ ] Menu closes with X button
- [ ] Active item highlighted

---

## 🔗 API Testing

### Using Browser (GET endpoints)

#### Dataset Info
```
http://localhost:8000/api/dataset-info
```

#### Genres List
```
http://localhost:8000/api/genres
```

#### Top Genres
```
http://localhost:8000/api/top-genres?limit=20
```

#### Artist Recommendations
```
http://localhost:8000/api/recommend/artist/Queen
```

#### Genre Recommendations
```
http://localhost:8000/api/recommend/genre/rock?limit=10
```

### Using cURL (POST endpoint)

#### Custom Features
```bash
curl -X POST http://localhost:8000/api/recommend/features \
  -H "Content-Type: application/json" \
  -d '{
    "acousticness": 0.5,
    "danceability": 0.8,
    "energy": 0.9,
    "instrumentalness": 0.1,
    "liveness": 0.3,
    "loudness": -5,
    "speechiness": 0.1,
    "tempo": 140,
    "valence": 0.9
  }'
```

### Swagger UI
```
http://localhost:8000/docs
```
Test all endpoints interactively!

---

## 🐛 Bug Testing

### Error Scenarios

#### Backend Down
- [ ] Stop backend server
- [ ] Try making recommendations
- [ ] Should show connection error

#### Invalid Input
- [ ] Empty artist name
- [ ] Very long artist name (1000+ chars)
- [ ] Special characters: `!@#$%^&*()`
- [ ] SQL injection attempt: `'; DROP TABLE--`

#### Network Issues
- [ ] Slow 3G simulation (Chrome DevTools)
- [ ] Offline mode
- [ ] Timeout scenarios

#### Edge Cases
- [ ] Load 1000+ favorites (performance test)
- [ ] Rapid clicking (rate limiting)
- [ ] Multiple simultaneous requests

---

## 📱 Cross-Browser Testing

### Desktop
- [ ] Chrome (latest)
- [ ] Firefox (latest)
- [ ] Edge (latest)
- [ ] Safari (if on Mac)

### Mobile
- [ ] Chrome Mobile (Android)
- [ ] Safari Mobile (iOS)
- [ ] Samsung Internet

### Responsive Breakpoints
- [ ] 320px (mobile small)
- [ ] 768px (tablet)
- [ ] 1024px (desktop)
- [ ] 1920px (large desktop)

---

## ⚡ Performance Testing

### Metrics to Check

#### Page Load
```
Target: < 3 seconds
Test: Chrome DevTools > Network > Disable Cache
```

#### API Response
```
Target: < 100ms
Test: Check API response times in Network tab
```

#### Memory Usage
```
Target: < 100MB
Test: Chrome DevTools > Performance > Memory
```

---

## 📊 Sample Test Results

### Artist Search Test
```
Input: "The Beatles"
Time: 85ms
Results: 10 songs
Avg Similarity: 92%
Status: ✅ PASS
```

### Genre Browse Test
```
Input: "rock"
Time: 65ms
Results: 15 songs
Status: ✅ PASS
```

### Custom Features Test
```
Input: Happy Song Config
Time: 120ms
Results: 10 songs
Status: ✅ PASS
```

---

## 🎯 Acceptance Criteria

### Must Pass (Critical)
- ✅ All 6 pages load successfully
- ✅ API calls return valid data
- ✅ Recommendations show similarity scores
- ✅ Charts render without errors
- ✅ Export functions work
- ✅ Favorites persist on reload

### Should Pass (Important)
- ✅ Mobile responsive on all pages
- ✅ Error messages display correctly
- ✅ Loading states appear
- ✅ Navigation active states work

### Nice to Have (Optional)
- ⭐ Smooth animations
- ⭐ Keyboard navigation
- ⭐ Accessibility (WCAG)
- ⭐ Dark mode toggle

---

## 📝 Test Report Template

```
Date: 2026-11-30
Tester: [Your Name]
Version: 1.0

Feature Tested: Artist Recommendations
Status: PASS / FAIL
Time: 85ms
Issues Found: 0
Comments: All test cases passed successfully
```

---

## ✅ Sign-Off Checklist

Before presenting/deploying:
- [ ] All manual tests passed
- [ ] API endpoints working
- [ ] No console errors
- [ ] No broken links
- [ ] Data displays correctly
- [ ] Export functions work
- [ ] Mobile responsive
- [ ] Cross-browser compatible
- [ ] Documentation complete
- [ ] Screenshots captured

---

**Testing Complete! 🎉**

If all tests pass, project is ready for:
- ✅ Presentation
- ✅ Demo
- ✅ Deployment
- ✅ Submission
