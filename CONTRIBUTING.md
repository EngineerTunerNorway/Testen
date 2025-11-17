# Contributing to Etsy Scam Link Detector

Thank you for your interest in contributing! This guide will help you get started.

## How to Contribute

### Reporting Bugs

If you find a bug:

1. **Check existing issues** - Your bug might already be reported
2. **Create a new issue** with:
   - Clear, descriptive title
   - Steps to reproduce the bug
   - Expected vs actual behavior
   - Screenshots if applicable
   - Chrome version and OS
   - Extension version

### Suggesting Features

We welcome feature suggestions:

1. **Check existing suggestions** - Avoid duplicates
2. **Create a new issue** with:
   - Clear description of the feature
   - Use case / problem it solves
   - Proposed implementation (optional)
   - Mockups or examples (optional)

### Adding Scam Patterns

Help improve detection by adding new patterns:

1. **Identify a pattern** - Found a new scam technique?
2. **Document it** - Provide examples (sanitized)
3. **Create a pull request** adding the pattern to `content.js`
4. **Explain why** - Help reviewers understand the pattern

Example:
```javascript
// In SCAM_PATTERNS.suspiciousDomains
/etsy-premium\.com/i,  // Fake premium membership scam
```

## Development Setup

### Prerequisites

- Google Chrome (latest version)
- Git
- Text editor (VS Code recommended)
- Basic JavaScript knowledge

### Getting Started

1. **Fork the repository**
   ```bash
   # On GitHub, click "Fork" button
   ```

2. **Clone your fork**
   ```bash
   git clone https://github.com/YOUR-USERNAME/Testen.git
   cd Testen
   ```

3. **Create a branch**
   ```bash
   git checkout -b feature/your-feature-name
   # or
   git checkout -b fix/your-bug-fix
   ```

4. **Load in Chrome**
   - Go to `chrome://extensions/`
   - Enable Developer mode
   - Click "Load unpacked"
   - Select the extension directory

### Making Changes

1. **Edit the code**
   - Make your changes in appropriate files
   - Follow existing code style
   - Add comments for complex logic

2. **Test thoroughly**
   - Load extension in Chrome
   - Test on real Etsy messages
   - Verify no console errors
   - Test edge cases

3. **Update documentation**
   - Update README.md if needed
   - Add JSDoc comments
   - Update CHANGELOG.md (if exists)

### Testing Guidelines

Before submitting:

- [ ] Extension loads without errors
- [ ] All existing features still work
- [ ] New features work as expected
- [ ] No console errors or warnings
- [ ] Tested on multiple Etsy message pages
- [ ] Privacy/security not compromised

### Code Style

Follow these conventions:

**JavaScript:**
```javascript
// Use meaningful variable names
const suspiciousLink = analyzeLi(...);

// Add JSDoc comments for functions
/**
 * Check if a URL is suspicious
 * @param {string} url - The URL to check
 * @param {string} messageText - Context from message
 * @returns {Object} Analysis result with score and reasons
 */
function isSuspiciousLink(url, messageText) {
  // ...
}

// Use const/let, not var
const pattern = /scam/i;
let score = 0;

// Clear conditionals
if (score >= threshold) {
  flagAsScam();
}
```

**CSS:**
```css
/* Use clear class names */
.scam-warning {
  color: #dc3545;
}

/* Group related properties */
.tooltip {
  /* Positioning */
  position: absolute;
  top: 0;
  left: 0;

  /* Display */
  display: none;

  /* Visual */
  background: white;
  border: 1px solid #ccc;
}
```

### Commit Guidelines

Write clear commit messages:

```bash
# Good commits
git commit -m "Add detection for fake shipping scams"
git commit -m "Fix tooltip positioning on mobile"
git commit -m "Update README with new installation steps"

# Bad commits
git commit -m "fix stuff"
git commit -m "update"
git commit -m "changes"
```

Format:
- Start with a verb (Add, Fix, Update, Remove)
- Be specific and concise
- Reference issue numbers if applicable

### Submitting Pull Requests

1. **Ensure quality**
   - All tests pass
   - Code is documented
   - No console errors
   - Follows code style

2. **Create pull request**
   - Go to GitHub repository
   - Click "New Pull Request"
   - Select your branch
   - Fill out the PR template

3. **PR checklist**
   - [ ] Descriptive title
   - [ ] Detailed description of changes
   - [ ] Reference related issues
   - [ ] Screenshots if UI changes
   - [ ] Tested in Chrome
   - [ ] Documentation updated

4. **Respond to feedback**
   - Address reviewer comments
   - Make requested changes
   - Be patient and respectful

## Development Tips

### Debugging

**View extension logs:**
```javascript
// content.js logs appear in page console
console.log('Content script:', data);

// background.js logs appear in extension console
// Go to chrome://extensions/ → Details → Inspect service worker
console.log('Background:', data);
```

**Test scam patterns:**
```javascript
// Create test cases in console
const testUrl = "http://bit.ly/suspicious";
const result = isSuspiciousLink(testUrl, "verify your account");
console.log(result);
```

**Reload extension:**
- Quick reload: Click refresh icon in `chrome://extensions/`
- Full reload: Remove and re-add extension
- Content scripts require page refresh

### Adding New Features

When adding features:

1. **Plan first** - Think through the implementation
2. **Start small** - MVP version first
3. **Test incrementally** - Test as you build
4. **Document** - Add comments and docs
5. **Consider performance** - Don't slow down Etsy
6. **Privacy first** - Never collect user data

### Common Tasks

**Add a new scam pattern:**
1. Open `content.js`
2. Find `SCAM_PATTERNS` object
3. Add pattern to appropriate array
4. Test with known scam examples

**Modify UI:**
1. HTML: Edit `popup.html`
2. Styles: Edit `popup.css`
3. Logic: Edit `popup.js`
4. Reload extension and test

**Change detection logic:**
1. Edit `content.js`
2. Modify `isSuspiciousLink()` function
3. Adjust scoring thresholds
4. Test with various URLs

## Project Structure

```
Testen/
├── manifest.json          # Extension config - permissions, scripts
├── content.js            # Runs on Etsy pages - main detection
├── background.js         # Service worker - handles reports
├── popup.html            # Extension popup UI
├── popup.js              # Popup logic - stats, settings
├── popup.css             # Popup styles
├── styles.css            # Styles injected into Etsy pages
├── icons/                # Extension icons
├── README.md             # Main documentation
├── INSTALL.md            # Installation guide
├── CONTRIBUTING.md       # This file
└── LICENSE               # MIT License
```

## Code of Conduct

### Our Standards

- Be respectful and inclusive
- Welcome newcomers
- Accept constructive criticism
- Focus on what's best for the community
- Show empathy towards others

### Unacceptable Behavior

- Harassment or discrimination
- Trolling or insulting comments
- Publishing others' private information
- Unethical or illegal activities

### Enforcement

Violations may result in:
1. Warning
2. Temporary ban
3. Permanent ban

Report issues to project maintainers.

## Questions?

- **General questions**: Create a GitHub issue with "Question" label
- **Security issues**: Report privately (don't create public issue)
- **Feature ideas**: Create an issue with "Enhancement" label

## Recognition

Contributors will be:
- Listed in CONTRIBUTORS.md (if we create one)
- Mentioned in release notes
- Credited in relevant documentation

Thank you for helping protect the Etsy community! 🛡️

---

**Happy coding!**
