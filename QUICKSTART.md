# Color Blast - Quick Start Guide

## 🎮 Current Status

Status: portfolio/prototype Kivy game. Not published on Google Play Store. Android build and submission are not verified; complete the checklist in this repo before any submission.

---

## ⚡ Quick Commands

### Run on Desktop (Test)
```bash
python main.py
```

### Build for Android
```bash
# Install build tools first
pip install buildozer cython

# Build APK (debug version)
buildozer android debug

# Build APK/AAB (release version, for a possible future submission; not verified)
buildozer android release
```

### Create/Update Game Assets
```bash
python create_assets.py
```

---

## 📋 Checklist Before Any Future Play Store Submission (Not Yet Submitted)

### Code & Testing
- [x] Game code implemented (prototype)
- [ ] APK/AAB builds without errors (not verified)
- [ ] Game tested on Android devices
- [ ] Crash/bug check on device completed

### Assets (Located in `data/` folder)
- [x] App Icon (512x512 PNG) - **icon.png**
- [x] Splash Screen (720x1280 PNG) - **presplash.png**
- [ ] Screenshots (1080x1920 or 1440x2560) - Add to `data/screenshots/`
- [ ] Promo graphic (1024x500) - Optional

### Legal Documents
- [x] Draft Privacy Policy - **PRIVACY_POLICY.md** (review before submission)
- [x] Draft Terms of Service - **TERMS_OF_SERVICE.md** (review before submission)

### Configuration
- [x] buildozer.spec configured
- [x] App version set (1.0.0)
- [x] Package name: com.colorblast
- [x] Target API 31+

### Store Listing
- [ ] App description written
- [ ] Screenshots uploaded
- [ ] Privacy policy URL set
- [ ] Pricing set (Free)

---

## 📁 What You Have

```
Color Blast Game Project
├── main.py                 # Prototype game application
├── buildozer.spec         # Android build configuration
├── requirements.txt       # Python dependencies
├── create_assets.py       # Asset generator script
├── README.md              # Full documentation
├── PRIVACY_POLICY.md      # Legal document
├── TERMS_OF_SERVICE.md    # Legal document
├── .github/
│   └── copilot-instructions.md
└── data/
    ├── icon.png           # App icon (generated)
    ├── presplash.png      # Splash screen (generated)
    └── ASSETS_GUIDE.md    # How to create custom assets
```

---

## 🚀 Future Steps If Publishing (Not Yet Done)

### Step 1: Test on Desktop
```bash
python main.py
```
Try the game to ensure it plays correctly.

### Step 2: Create Custom Assets (Optional)
If you want custom icon/splash instead of generated ones:
1. Follow `data/ASSETS_GUIDE.md`
2. Use Canva, GIMP, or Photoshop
3. Replace icon.png and presplash.png

### Step 3: Add Screenshots
1. Build APK: `buildozer android debug`
2. Install on Android device
3. Take 3-5 gameplay screenshots
4. Save to `data/screenshots/`

### Step 4: Build Release APK
```bash
buildozer android release
```

### Step 5: Create Google Play Account (Future Step)
- Visit: play.google.com/console
- Pay $25 one-time developer fee
- Create new application

### Step 6: Submit to Play Store (Future Step, After Checklist)
1. Create app listing
2. Upload APK
3. Add screenshots and description
4. Set privacy policy (use PRIVACY_POLICY.md)
5. Select "Games > Puzzle" category
6. Submit for review (takes 2-24 hours)

---

## 🎯 Game Features

✨ **Gameplay**
- Tap to select colored blocks
- Match blocks of same color to score points
- 6 vibrant colors: Red, Blue, Green, Yellow, Orange, Purple
- Scoring system (10 points per matched block)

🎨 **Design**
- Clean, colorful UI
- Mobile-style interface (device testing not verified)
- Smooth gameplay
- No ads or in-app purchases (free to play)

📱 **Compatibility**
- Targets Android 5.0+ (API 21+) in buildozer.spec; not device-verified
- Works offline (no internet required)
- APK size not verified (no verified Android build yet)
- Screen-size behaviour not verified on devices

---

## 💡 Pro Tips

1. **Customize colors**: Edit the color palette in main.py lines 46-52
2. **Adjust difficulty**: Change number of blocks in GameBoard (line 139)
3. **Add features**: Extend with power-ups, levels, sounds
4. **Monetization**: Consider optional ad integration or in-app purchases

---

## 🔧 Troubleshooting

**Q: buildozer not found?**
```bash
pip install buildozer
```

**Q: Game window too small?**
Edit main.py line 14-15 to adjust window size

**Q: Want to change app colors?**
Edit main.py lines 46-52 (color definitions)

---

## 📞 Support Resources

- Kivy Documentation: kivy.org
- Buildozer Guide: buildozer.readthedocs.io
- Google Play Console: play.google.com/console
- Android Developer: developer.android.com

---

## 📌 Current Status

This portfolio/prototype game is **not published** and includes:
✅ Prototype game code
✅ Draft legal documents for a future listing (compliance not verified)
✅ Build configuration (Android build not verified)
✅ Generated assets
✅ Documentation and a future submission checklist

**Start with Step 1 above; complete the checklist before considering submission.**

---

*Color Blast v1.0.0 - Portfolio/prototype Kivy game, not published*
