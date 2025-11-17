# 🛡️ Etsy Scam Link Detector

A Chrome extension that automatically detects and reports scam links from malicious messages on Etsy, protecting users from phishing attacks and fraud.

## Features

### 🔍 Real-time Detection
- Automatically scans all links in Etsy messages
- Monitors for new messages in real-time
- Uses multiple detection patterns to identify scams

### 🚨 Smart Pattern Matching
Detects various scam indicators:
- **Suspicious domains**: URL shorteners, fake Etsy lookalike domains
- **Phishing keywords**: "verify account", "suspended", "urgent action", etc.
- **Malicious patterns**: IP addresses, excessive subdomains, suspicious URL paths
- **Context analysis**: Combines URL and message text analysis for accurate detection

### ⚡ Instant Warnings
- Visual alerts on suspicious links (red border and warning badge)
- Detailed tooltips showing risk score and reasons
- Click protection with confirmation dialogs
- Browser notifications for detected threats

### 📊 Statistics Dashboard
- Track links scanned
- Monitor threats detected
- View reports submitted
- Recent detections history

### ⚙️ Customizable Settings
- Auto-report detected scams
- Toggle notifications
- Adjustable detection sensitivity (Low/Medium/High)

## Installation

### Option 1: Load Unpacked (Development Mode)

1. **Download the Extension**
   ```bash
   git clone <repository-url>
   cd Testen
   ```

2. **Create Icons** (Optional but recommended)

   Open `create-icons.html` in Chrome and click the buttons to download:
   - icon16.png
   - icon48.png
   - icon128.png

   Save them to the `icons/` directory.

3. **Load in Chrome**
   - Open Chrome and navigate to `chrome://extensions/`
   - Enable "Developer mode" (toggle in top-right corner)
   - Click "Load unpacked"
   - Select the extension directory (`/home/user/Testen`)

4. **Verify Installation**
   - The extension icon should appear in your Chrome toolbar
   - Click it to open the popup and verify it works

### Option 2: Chrome Web Store (Coming Soon)
This extension will be submitted to the Chrome Web Store for easier installation.

## Usage

### Getting Started

1. **Navigate to Etsy Messages**
   - Go to https://www.etsy.com/your/conversations
   - Or open any Etsy message thread

2. **Automatic Protection**
   - The extension automatically scans all messages
   - Suspicious links are highlighted in red with warning badges
   - Hover over warnings to see details

3. **View Statistics**
   - Click the extension icon in your toolbar
   - View real-time statistics and recent detections
   - Customize settings as needed

### Manual Reporting on Etsy

When a scam is detected, you should also manually report it to Etsy:

1. Click the three dots (...) on the suspicious message
2. Select "Report this member"
3. Choose "Spam or suspicious content"
4. Submit your report

**Important**: Never click suspicious links, even if you're curious!

## How It Works

### Detection Algorithm

The extension uses a multi-layered approach:

1. **Domain Analysis**
   - Checks against known scam domains
   - Identifies URL shorteners (bit.ly, tinyurl, etc.)
   - Detects Etsy lookalike domains (etsy-secure, etsyy.com, etc.)

2. **Pattern Matching**
   - Scans for phishing keywords in messages
   - Identifies urgent/threatening language
   - Detects suspicious URL structures

3. **Risk Scoring**
   - Each suspicious indicator adds to the risk score
   - Links with score ≥ 3 are flagged as threats
   - Higher scores trigger stronger warnings

4. **Real-time Monitoring**
   - MutationObserver watches for new messages
   - Periodic rescans ensure nothing is missed
   - Instant visual feedback

### Privacy & Security

- **No data collection**: Your browsing data stays private
- **Local processing**: All detection happens in your browser
- **No external requests**: Doesn't send data to third-party servers
- **Open source**: Fully transparent and auditable code

## File Structure

```
Testen/
├── manifest.json          # Extension configuration
├── content.js            # Main detection logic (injected into Etsy)
├── background.js         # Service worker for reports & notifications
├── popup.html            # Extension popup UI
├── popup.js              # Popup functionality
├── popup.css             # Popup styles
├── styles.css            # Content script styles
├── icons/                # Extension icons
│   ├── icon16.png
│   ├── icon48.png
│   └── icon128.png
├── create-icons.html     # Icon generator tool
└── README.md             # This file
```

## Configuration

### Detection Sensitivity

Adjust in the extension popup:

- **Low**: Only flags obvious scams (score ≥ 5)
- **Medium**: Balanced protection (score ≥ 3) - Default
- **High**: Maximum protection (score ≥ 2)

### Scam Patterns

You can customize detection patterns in `content.js`:

```javascript
const SCAM_PATTERNS = {
  suspiciousDomains: [
    // Add your patterns here
  ],
  suspiciousKeywords: [
    // Add your patterns here
  ],
  suspiciousUrls: [
    // Add your patterns here
  ]
};
```

## Common Scam Indicators

Be aware of these red flags in messages:

### Urgent Messages
- "Your account will be suspended"
- "Act now or lose access"
- "Verify within 24 hours"

### Fake Security Alerts
- "Unusual activity detected"
- "Confirm your identity"
- "Security verification required"

### Too Good to Be True
- "You've won a prize"
- "Congratulations!"
- "Exclusive offer just for you"

### Suspicious Links
- URL shorteners (bit.ly, tinyurl)
- Domains similar to Etsy (etsyy.com, etsy-secure.com)
- Links asking for login or payment info

## Troubleshooting

### Extension Not Working

1. **Check if it's loaded**
   - Go to `chrome://extensions/`
   - Verify "Etsy Scam Detector" is enabled

2. **Refresh Etsy**
   - Close and reopen Etsy tabs
   - The extension activates on page load

3. **Check Console**
   - Open DevTools (F12)
   - Look for "Etsy Scam Detector" messages in console

### No Detections Showing

1. **Verify you're on Etsy messages**
   - URL should contain `etsy.com/your/conversations` or `etsy.com/messages/`

2. **Check sensitivity settings**
   - Lower sensitivity may miss some threats
   - Try increasing to "High" temporarily

3. **Clear and reload**
   - Click "Clear History" in popup
   - Refresh the Etsy page

### False Positives

If legitimate links are flagged:
- Report the issue with the specific URL
- Temporarily lower sensitivity
- The extension prioritizes safety over convenience

## Development

### Prerequisites
- Google Chrome (latest version)
- Basic knowledge of JavaScript and Chrome Extensions

### Testing

1. **Manual Testing**
   ```javascript
   // Open Etsy messages and inject test scam links
   // Check if they're detected and flagged
   ```

2. **Console Logging**
   - Open DevTools on Etsy
   - Watch for detection logs
   - Verify pattern matching

3. **Test Patterns**
   Create test messages with:
   - bit.ly links
   - "verify account" text
   - Fake Etsy domains

### Contributing

Contributions welcome! To contribute:

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test thoroughly
5. Submit a pull request

### Adding New Patterns

To add new scam patterns:

1. Edit `content.js`
2. Add patterns to `SCAM_PATTERNS` object
3. Test with known scam examples
4. Submit PR with examples

## Legal & Disclaimer

### Important Notes

- This extension is **NOT affiliated with Etsy, Inc.**
- Provided "as is" without warranties
- Use at your own discretion
- Cannot guarantee 100% detection rate
- Users should remain vigilant

### Responsible Use

This tool is for:
- ✅ Protecting yourself from scams
- ✅ Reporting suspicious activity to Etsy
- ✅ Educational purposes

NOT for:
- ❌ Automated mass reporting
- ❌ Harassment or false reports
- ❌ Circumventing Etsy's terms of service

## Support

### Getting Help

- **Issues**: Report bugs via GitHub Issues
- **Questions**: Check existing issues or create new one
- **Etsy Support**: For account issues, contact Etsy directly

### Reporting Scams to Etsy

This extension helps identify scams, but you should:
1. Report suspicious members through Etsy's official channels
2. Never share personal information with suspicious users
3. Use Etsy's secure payment system only

## Roadmap

### Planned Features

- [ ] Machine learning-based detection
- [ ] Community-shared scam database
- [ ] Browser action on detection
- [ ] Export reports as CSV
- [ ] Multi-language support
- [ ] Firefox version
- [ ] Integration with Etsy's official reporting API (if available)

### Version History

**v1.0.0** (Current)
- Initial release
- Basic scam detection
- Real-time monitoring
- Statistics dashboard
- Customizable settings

## License

MIT License - see LICENSE file for details

## Acknowledgments

- Created to protect the Etsy community from fraud
- Inspired by user-reported scam attempts
- Built with security and privacy in mind

---

**Stay Safe! 🛡️**

Remember: When in doubt, don't click. Report suspicious messages to Etsy immediately.
