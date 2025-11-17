/**
 * Etsy Scam Detector - Popup Script
 * Handles UI interactions and displays statistics
 */

// DOM elements
const linksScannedEl = document.getElementById('linksScanned');
const threatsDetectedEl = document.getElementById('threatsDetected');
const reportsSubmittedEl = document.getElementById('reportsSubmitted');
const reportsListEl = document.getElementById('reportsList');
const clearReportsBtn = document.getElementById('clearReports');
const autoReportCheckbox = document.getElementById('autoReport');
const notificationsCheckbox = document.getElementById('notifications');
const sensitivitySelect = document.getElementById('sensitivity');

/**
 * Load and display statistics
 */
function loadStatistics() {
  chrome.runtime.sendMessage({ type: 'GET_STATS' }, (response) => {
    if (response && response.stats) {
      const stats = response.stats;
      linksScannedEl.textContent = stats.linksScanned.toLocaleString();
      threatsDetectedEl.textContent = stats.threatsDetected.toLocaleString();
      reportsSubmittedEl.textContent = stats.reportsSubmitted.toLocaleString();
    }
  });
}

/**
 * Load and display recent reports
 */
function loadReports() {
  chrome.runtime.sendMessage({ type: 'GET_REPORTS' }, (response) => {
    if (response && response.reports) {
      displayReports(response.reports);
    }
  });
}

/**
 * Display reports in the UI
 */
function displayReports(reports) {
  if (reports.length === 0) {
    reportsListEl.innerHTML = '<p class="no-reports">No threats detected yet. Keep browsing safely!</p>';
    clearReportsBtn.style.display = 'none';
    return;
  }

  clearReportsBtn.style.display = 'block';

  // Show only the 10 most recent reports
  const recentReports = reports.slice(0, 10);

  reportsListEl.innerHTML = recentReports.map(report => {
    const date = new Date(report.reportedAt);
    const timeAgo = getTimeAgo(date);
    const shortUrl = report.url.length > 50 ? report.url.substring(0, 50) + '...' : report.url;

    return `
      <div class="report-item">
        <div class="report-header">
          <span class="risk-badge risk-${getRiskLevel(report.score)}">
            Risk: ${report.score}/10
          </span>
          <span class="report-time">${timeAgo}</span>
        </div>
        <div class="report-url" title="${escapeHtml(report.url)}">${escapeHtml(shortUrl)}</div>
        <div class="report-reasons">${report.reasons.join(', ')}</div>
      </div>
    `;
  }).join('');
}

/**
 * Get risk level class based on score
 */
function getRiskLevel(score) {
  if (score >= 7) return 'high';
  if (score >= 4) return 'medium';
  return 'low';
}

/**
 * Get human-readable time ago
 */
function getTimeAgo(date) {
  const seconds = Math.floor((new Date() - date) / 1000);

  if (seconds < 60) return 'Just now';
  if (seconds < 3600) return `${Math.floor(seconds / 60)}m ago`;
  if (seconds < 86400) return `${Math.floor(seconds / 3600)}h ago`;
  if (seconds < 604800) return `${Math.floor(seconds / 86400)}d ago`;

  return date.toLocaleDateString();
}

/**
 * Escape HTML to prevent XSS
 */
function escapeHtml(text) {
  const div = document.createElement('div');
  div.textContent = text;
  return div.innerHTML;
}

/**
 * Load settings
 */
function loadSettings() {
  chrome.runtime.sendMessage({ type: 'GET_SETTINGS' }, (response) => {
    if (response && response.settings) {
      const settings = response.settings;
      autoReportCheckbox.checked = settings.autoReport !== false;
      notificationsCheckbox.checked = settings.notifications !== false;
      sensitivitySelect.value = settings.sensitivity || 'medium';
    }
  });
}

/**
 * Save settings
 */
function saveSettings() {
  const settings = {
    autoReport: autoReportCheckbox.checked,
    notifications: notificationsCheckbox.checked,
    sensitivity: sensitivitySelect.value
  };

  chrome.runtime.sendMessage({
    type: 'UPDATE_SETTINGS',
    settings: settings
  }, (response) => {
    if (response && response.success) {
      // Show brief confirmation
      showConfirmation('Settings saved');
    }
  });
}

/**
 * Show brief confirmation message
 */
function showConfirmation(message) {
  const confirmation = document.createElement('div');
  confirmation.className = 'confirmation-message';
  confirmation.textContent = message;
  confirmation.style.cssText = `
    position: fixed;
    top: 10px;
    right: 10px;
    background: #28a745;
    color: white;
    padding: 10px 15px;
    border-radius: 5px;
    box-shadow: 0 2px 10px rgba(0,0,0,0.2);
    z-index: 10000;
    animation: slideIn 0.3s ease-out;
  `;

  document.body.appendChild(confirmation);

  setTimeout(() => {
    confirmation.style.animation = 'slideOut 0.3s ease-out';
    setTimeout(() => confirmation.remove(), 300);
  }, 2000);
}

/**
 * Clear all reports
 */
function clearReports() {
  if (confirm('Are you sure you want to clear all threat reports?')) {
    chrome.runtime.sendMessage({ type: 'CLEAR_REPORTS' }, (response) => {
      if (response && response.success) {
        loadReports();
        showConfirmation('Reports cleared');
      }
    });
  }
}

/**
 * Initialize popup
 */
function initialize() {
  loadStatistics();
  loadReports();
  loadSettings();

  // Set up event listeners
  clearReportsBtn.addEventListener('click', clearReports);
  autoReportCheckbox.addEventListener('change', saveSettings);
  notificationsCheckbox.addEventListener('change', saveSettings);
  sensitivitySelect.addEventListener('change', saveSettings);

  // Refresh stats every 2 seconds while popup is open
  setInterval(loadStatistics, 2000);
  setInterval(loadReports, 5000);
}

// Initialize when DOM is ready
document.addEventListener('DOMContentLoaded', initialize);
