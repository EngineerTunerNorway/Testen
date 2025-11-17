# Installation Guide

Quick guide to install the Etsy Scam Link Detector Chrome Extension.

## Prerequisites

- Google Chrome browser (version 88 or later)
- Basic computer skills

## Step-by-Step Installation

### 1. Download the Extension

**Option A: Clone from Git**
```bash
git clone <repository-url>
cd Testen
```

**Option B: Download ZIP**
- Download the repository as a ZIP file
- Extract to a folder on your computer
- Remember the folder location

### 2. Generate Icons (Recommended)

The extension needs icons to display properly in Chrome.

**Easy Method:**
1. Open the file `create-icons.html` in Chrome
2. Click each button to download the three icon sizes:
   - icon16.png (16x16 pixels)
   - icon48.png (48x48 pixels)
   - icon128.png (128x128 pixels)
3. Save all icons to the `icons/` folder in the extension directory

**Alternative Method:**
If you have image editing software (Photoshop, GIMP, etc.):
1. Create three PNG images with the required sizes
2. Design should represent security (shield, lock, etc.)
3. Suggested colors: Purple (#667eea) and red (#dc3545)
4. Save them as icon16.png, icon48.png, and icon128.png in `icons/`

**Skip for Now:**
The extension will work without custom icons (Chrome will use a default icon).

### 3. Load Extension in Chrome

1. **Open Chrome Extensions Page**
   - Type `chrome://extensions/` in the address bar
   - Or: Menu (⋮) → More Tools → Extensions

2. **Enable Developer Mode**
   - Look for "Developer mode" toggle in the top-right
   - Click to enable it

3. **Load the Extension**
   - Click "Load unpacked" button
   - Browse to the extension folder (where manifest.json is)
   - Click "Select Folder"

4. **Verify Installation**
   - You should see "Etsy Scam Link Detector" in your extensions list
   - The extension icon appears in your Chrome toolbar
   - Status should show "Enabled"

### 4. Test the Extension

1. **Open Extension Popup**
   - Click the extension icon in your toolbar
   - You should see the statistics dashboard

2. **Visit Etsy Messages**
   - Go to https://www.etsy.com/your/conversations
   - Log in if needed
   - Open any message thread

3. **Verify It's Working**
   - Check the browser console (F12) for "Etsy Scam Detector" messages
   - The extension should be actively scanning messages

## Troubleshooting

### "Manifest file is missing or unreadable"
- Ensure you selected the correct folder (containing manifest.json)
- Check that manifest.json is not corrupted
- Try re-downloading the extension

### "Could not load extension"
- Check Chrome version (needs v88+)
- Verify all files are present
- Look for error details in the Extensions page

### Extension Icon Not Showing
- Icons are optional but recommended
- Generate icons using create-icons.html
- Reload the extension after adding icons

### Not Detecting Links
- Ensure you're on Etsy messages page
- Refresh the page after installing extension
- Check that extension is enabled
- Look for console errors (F12)

## Updating

When updates are available:

1. Download the new version
2. Go to `chrome://extensions/`
3. Find "Etsy Scam Link Detector"
4. Click the refresh/reload icon (circular arrow)
5. Or remove and reinstall the extension

## Uninstalling

To remove the extension:

1. Go to `chrome://extensions/`
2. Find "Etsy Scam Link Detector"
3. Click "Remove"
4. Confirm removal
5. Optionally delete the extension folder from your computer

## Privacy & Permissions

This extension requires:

- **storage**: Save your settings and statistics
- **notifications**: Alert you of detected scams
- **activeTab**: Read Etsy messages to scan for scams
- **host_permissions (*.etsy.com)**: Only works on Etsy websites

The extension:
- ✅ Processes everything locally in your browser
- ✅ Does NOT send data to external servers
- ✅ Does NOT collect personal information
- ✅ Does NOT track your browsing

## Getting Help

- Check the main [README.md](README.md) for detailed documentation
- Look for existing issues in the repository
- Create a new issue if you need help

## Next Steps

After installation:

1. Visit the extension popup to configure settings
2. Browse your Etsy messages normally
3. The extension works automatically in the background
4. Review the statistics to see threats detected
5. Always report suspicious messages to Etsy manually

---

**Installation complete! You're now protected from Etsy scams. 🛡️**
