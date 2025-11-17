/**
 * Etsy Scam Link Detector - Content Script
 * Monitors Etsy messages for suspicious links and reports them
 */

// Scam patterns to detect
const SCAM_PATTERNS = {
  // Common phishing domains
  suspiciousDomains: [
    /bit\.ly/i,
    /tinyurl/i,
    /goo\.gl/i,
    /t\.co/i,
    /ow\.ly/i,
    /is\.gd/i,
    /buff\.ly/i,
    /adf\.ly/i,
    /cutt\.ly/i,
    /rb\.gy/i,
    /shorturl/i,
    /tiny\.cc/i,
    // Etsy lookalike domains
    /etsy-.*\.com/i,
    /etsyy\.com/i,
    /etzy\.com/i,
    /etsysecure/i,
    /etsy-support/i,
    /etsy-payment/i,
    /etsy-verify/i,
    /etsy-account/i,
    /.*etsy.*\.(tk|ml|ga|cf|gq)/i
  ],

  // Suspicious keywords in messages
  suspiciousKeywords: [
    /verify.*account/i,
    /suspended.*account/i,
    /urgent.*action/i,
    /click.*here.*immediately/i,
    /confirm.*identity/i,
    /update.*payment/i,
    /verify.*payment/i,
    /claim.*refund/i,
    /winner/i,
    /congratulations.*won/i,
    /act.*now/i,
    /limited.*time/i,
    /expire.*\d+.*hours?/i,
    /reset.*password/i,
    /unusual.*activity/i,
    /locked.*account/i,
    /security.*alert/i,
    /reactivate.*account/i
  ],

  // Suspicious URL patterns
  suspiciousUrls: [
    /login/i,
    /signin/i,
    /verify/i,
    /secure/i,
    /account/i,
    /update/i,
    /confirm/i,
    /suspension/i,
    /alert/i
  ]
};

// Statistics
let stats = {
  linksScanned: 0,
  threatsDetected: 0,
  reportsSubmitted: 0
};

// Load stats from storage
chrome.storage.local.get(['stats'], (result) => {
  if (result.stats) {
    stats = result.stats;
  }
});

/**
 * Check if a URL is suspicious
 */
function isSuspiciousLink(url, messageText) {
  try {
    const urlObj = new URL(url);
    const hostname = urlObj.hostname.toLowerCase();
    const fullUrl = url.toLowerCase();

    // Check if it's a legitimate Etsy domain
    if (hostname === 'etsy.com' || hostname === 'www.etsy.com' || hostname.endsWith('.etsy.com')) {
      // It's a real Etsy domain, but check for suspicious paths
      const hasSuspiciousPath = SCAM_PATTERNS.suspiciousUrls.some(pattern =>
        pattern.test(urlObj.pathname)
      );

      if (!hasSuspiciousPath) {
        return { suspicious: false, score: 0 };
      }
    }

    let suspicionScore = 0;
    const reasons = [];

    // Check for suspicious domains
    for (const pattern of SCAM_PATTERNS.suspiciousDomains) {
      if (pattern.test(hostname) || pattern.test(fullUrl)) {
        suspicionScore += 3;
        reasons.push('Suspicious domain or URL shortener');
        break;
      }
    }

    // Check for suspicious URL patterns
    for (const pattern of SCAM_PATTERNS.suspiciousUrls) {
      if (pattern.test(fullUrl)) {
        suspicionScore += 2;
        reasons.push('Suspicious URL pattern');
        break;
      }
    }

    // Check message text for suspicious keywords
    if (messageText) {
      for (const pattern of SCAM_PATTERNS.suspiciousKeywords) {
        if (pattern.test(messageText)) {
          suspicionScore += 2;
          reasons.push('Suspicious message content');
          break;
        }
      }
    }

    // Check for IP addresses instead of domains
    if (/\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3}/.test(hostname)) {
      suspicionScore += 3;
      reasons.push('URL uses IP address instead of domain');
    }

    // Check for excessive subdomain levels
    const subdomainLevels = hostname.split('.').length;
    if (subdomainLevels > 4) {
      suspicionScore += 1;
      reasons.push('Excessive subdomains');
    }

    return {
      suspicious: suspicionScore >= 3,
      score: suspicionScore,
      reasons: reasons,
      url: url
    };

  } catch (e) {
    // Invalid URL
    return { suspicious: false, score: 0 };
  }
}

/**
 * Flag a suspicious link in the UI
 */
function flagSuspiciousLink(linkElement, analysis) {
  // Add visual warning
  linkElement.style.border = '2px solid #ff0000';
  linkElement.style.backgroundColor = '#fff3cd';
  linkElement.style.padding = '2px 4px';
  linkElement.style.borderRadius = '3px';

  // Create warning badge
  const warning = document.createElement('span');
  warning.className = 'etsy-scam-warning';
  warning.innerHTML = '⚠️ SUSPICIOUS LINK';
  warning.style.cssText = `
    color: #dc3545;
    font-weight: bold;
    margin-left: 8px;
    font-size: 12px;
    background: #fff3cd;
    padding: 2px 6px;
    border-radius: 3px;
    border: 1px solid #ffc107;
  `;

  // Insert warning after link
  linkElement.parentNode.insertBefore(warning, linkElement.nextSibling);

  // Add tooltip with details
  const tooltip = document.createElement('div');
  tooltip.className = 'etsy-scam-tooltip';
  tooltip.innerHTML = `
    <strong>⚠️ Warning: Potential Scam</strong><br>
    Risk Score: ${analysis.score}/10<br>
    Reasons: ${analysis.reasons.join(', ')}<br>
    <em>Do not click this link. Report this message to Etsy.</em>
  `;
  tooltip.style.cssText = `
    display: none;
    position: absolute;
    background: #fff;
    border: 2px solid #dc3545;
    padding: 10px;
    border-radius: 5px;
    box-shadow: 0 2px 10px rgba(0,0,0,0.3);
    z-index: 10000;
    max-width: 300px;
    font-size: 12px;
    line-height: 1.4;
  `;

  document.body.appendChild(tooltip);

  warning.addEventListener('mouseenter', (e) => {
    const rect = warning.getBoundingClientRect();
    tooltip.style.display = 'block';
    tooltip.style.left = rect.left + 'px';
    tooltip.style.top = (rect.bottom + 5) + 'px';
  });

  warning.addEventListener('mouseleave', () => {
    tooltip.style.display = 'none';
  });

  // Prevent accidental clicks
  linkElement.addEventListener('click', (e) => {
    e.preventDefault();
    e.stopPropagation();

    const confirmClick = confirm(
      `⚠️ WARNING: This link appears to be a SCAM!\n\n` +
      `Risk Score: ${analysis.score}/10\n` +
      `Reasons: ${analysis.reasons.join(', ')}\n\n` +
      `Are you SURE you want to continue?\n\n` +
      `We strongly recommend reporting this message to Etsy instead.`
    );

    if (!confirmClick) {
      return false;
    }
  }, true);
}

/**
 * Report suspicious link to background script
 */
function reportSuspiciousLink(analysis, messageElement) {
  const messageText = messageElement ? messageElement.textContent : '';
  const timestamp = new Date().toISOString();

  chrome.runtime.sendMessage({
    type: 'REPORT_SCAM',
    data: {
      url: analysis.url,
      score: analysis.score,
      reasons: analysis.reasons,
      messageText: messageText.substring(0, 500), // Limit text length
      timestamp: timestamp,
      pageUrl: window.location.href
    }
  }, (response) => {
    if (response && response.success) {
      stats.reportsSubmitted++;
      updateStats();
      console.log('Scam link reported successfully');
    }
  });

  stats.threatsDetected++;
  updateStats();
}

/**
 * Update statistics
 */
function updateStats() {
  chrome.storage.local.set({ stats: stats });
}

/**
 * Scan all links in a message
 */
function scanMessage(messageElement) {
  const links = messageElement.querySelectorAll('a[href]');

  links.forEach(link => {
    const url = link.href;
    if (!url || url.startsWith('javascript:')) return;

    stats.linksScanned++;

    const messageText = messageElement.textContent;
    const analysis = isSuspiciousLink(url, messageText);

    if (analysis.suspicious) {
      console.log('Suspicious link detected:', analysis);
      flagSuspiciousLink(link, analysis);
      reportSuspiciousLink(analysis, messageElement);
    }
  });

  updateStats();
}

/**
 * Scan all messages on the page
 */
function scanAllMessages() {
  // Try different selectors for Etsy message containers
  const selectors = [
    '.conversation-message',
    '[data-message]',
    '.message-content',
    '.thread-message',
    '[class*="message"]',
    '[class*="conversation"]'
  ];

  let messages = [];
  for (const selector of selectors) {
    const elements = document.querySelectorAll(selector);
    if (elements.length > 0) {
      messages = Array.from(elements);
      break;
    }
  }

  console.log(`Etsy Scam Detector: Scanning ${messages.length} messages`);
  messages.forEach(scanMessage);
}

/**
 * Initialize mutation observer to watch for new messages
 */
function initializeObserver() {
  const observer = new MutationObserver((mutations) => {
    mutations.forEach((mutation) => {
      mutation.addedNodes.forEach((node) => {
        if (node.nodeType === 1) { // Element node
          // Check if the node itself is a message
          if (node.matches && (
            node.matches('.conversation-message') ||
            node.matches('[data-message]') ||
            node.matches('.message-content')
          )) {
            scanMessage(node);
          }

          // Check for messages within the node
          const messages = node.querySelectorAll ?
            node.querySelectorAll('.conversation-message, [data-message], .message-content') :
            [];
          messages.forEach(scanMessage);
        }
      });
    });
  });

  observer.observe(document.body, {
    childList: true,
    subtree: true
  });

  console.log('Etsy Scam Detector: Observer initialized');
}

/**
 * Initialize the extension
 */
function initialize() {
  console.log('Etsy Scam Detector: Initializing...');

  // Check if we're on an Etsy messages page
  if (window.location.href.includes('etsy.com')) {
    // Initial scan
    scanAllMessages();

    // Set up observer for new messages
    initializeObserver();

    // Periodic rescan (every 5 seconds)
    setInterval(scanAllMessages, 5000);

    console.log('Etsy Scam Detector: Active and monitoring');
  }
}

// Start when DOM is ready
if (document.readyState === 'loading') {
  document.addEventListener('DOMContentLoaded', initialize);
} else {
  initialize();
}
