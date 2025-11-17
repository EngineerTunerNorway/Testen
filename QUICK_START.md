# Quick Start Guide

Get up and running with Etsy Scam Link Detector in 5 minutes!

## TL;DR

1. Download/clone this repository
2. Open `chrome://extensions/` in Chrome
3. Enable "Developer mode"
4. Click "Load unpacked" → Select this folder
5. Visit Etsy messages - you're protected!

## 3-Step Installation

### Step 1: Get the Extension
```bash
git clone <repository-url>
cd Testen
```

### Step 2: Load in Chrome
1. Open Chrome
2. Go to `chrome://extensions/`
3. Turn on "Developer mode" (top right)
4. Click "Load unpacked"
5. Select the `Testen` folder

### Step 3: Use It
1. Go to https://www.etsy.com/your/conversations
2. Extension automatically scans messages
3. Suspicious links are highlighted in red

Done! 🎉

## What You'll See

### ⚠️ When Scam Detected
- Red border around suspicious links
- "⚠️ SUSPICIOUS LINK" warning badge
- Hover for details (risk score, reasons)
- Click protection (confirmation required)

### 📊 Extension Popup
Click the extension icon to view:
- Links scanned counter
- Threats detected count
- Reports submitted
- Recent detections list
- Settings panel

## Essential Features

### Auto-Protection
- ✅ Automatic scanning of all messages
- ✅ Real-time detection of new messages
- ✅ Instant visual warnings
- ✅ Click protection on scam links

### Smart Detection
Catches:
- URL shorteners (bit.ly, tinyurl, etc.)
- Fake Etsy domains (etsy-secure.com, etsyy.com)
- Phishing keywords ("verify account", "suspended")
- Suspicious patterns

## Settings

Access via extension popup:

| Setting | Default | Description |
|---------|---------|-------------|
| Auto-report | On | Log detected scams automatically |
| Notifications | On | Show alerts when scams found |
| Sensitivity | Medium | Detection threshold |

### Sensitivity Levels
- **Low**: Only obvious scams (fewer false positives)
- **Medium**: Balanced (recommended)
- **High**: Maximum protection (may flag legitimate links)

## Common Questions

**Q: Will it slow down Etsy?**
A: No, processing is very lightweight.

**Q: Does it send my data anywhere?**
A: No, everything stays in your browser.

**Q: What if it flags a real link?**
A: You can still click through with confirmation. Lower sensitivity if needed.

**Q: Do I need to do anything?**
A: No! Just install and browse normally.

**Q: Where do reports go?**
A: Logged locally. Manually report to Etsy separately.

## Red Flags to Watch For

Even with the extension, stay alert:

🚩 **Urgent language** - "Act now!", "Account suspended"
🚩 **Shortened URLs** - bit.ly, tinyurl, etc.
🚩 **Fake domains** - Not from etsy.com
🚩 **Requests for info** - Never give passwords/payment info via messages
🚩 **Too good to be true** - Surprise prizes, exclusive offers

## Manual Reporting to Etsy

When scam detected:
1. Don't click the link
2. Click (...) on the message
3. Select "Report this member"
4. Choose "Spam or suspicious content"
5. Submit

## Need Help?

- 📖 Full docs: [README.md](README.md)
- 🔧 Installation issues: [INSTALL.md](INSTALL.md)
- 🐛 Found a bug: Create GitHub issue
- 💡 Feature idea: Create GitHub issue

## Next Steps

After installation:
1. ✅ Visit Etsy messages to test
2. ✅ Check extension popup for stats
3. ✅ Customize settings if needed
4. ✅ Star the repo if helpful!

---

**You're now protected! Browse Etsy safely. 🛡️**

Remember: This extension helps detect scams, but always use common sense!
