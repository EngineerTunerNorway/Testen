/**
 * Etsy Scam Link Detector - Background Service Worker
 * Handles scam reports, notifications, and data storage
 */

// Storage for reported scams
let reportedScams = [];
let settings = {
  autoReport: true,
  notifications: true,
  sensitivity: 'medium' // low, medium, high
};

// Initialize extension
chrome.runtime.onInstalled.addListener(() => {
  console.log('Etsy Scam Detector installed');

  // Load saved data
  chrome.storage.local.get(['reportedScams', 'settings'], (result) => {
    if (result.reportedScams) {
      reportedScams = result.reportedScams;
    }
    if (result.settings) {
      settings = result.settings;
    }
  });

  // Set default badge
  chrome.action.setBadgeBackgroundColor({ color: '#dc3545' });
  chrome.action.setBadgeText({ text: '0' });
});

/**
 * Handle messages from content scripts
 */
chrome.runtime.onMessage.addListener((message, sender, sendResponse) => {
  if (message.type === 'REPORT_SCAM') {
    handleScamReport(message.data, sender);
    sendResponse({ success: true });
    return true;
  }

  if (message.type === 'GET_STATS') {
    getStatistics().then(stats => {
      sendResponse({ stats: stats });
    });
    return true;
  }

  if (message.type === 'GET_REPORTS') {
    sendResponse({ reports: reportedScams });
    return true;
  }

  if (message.type === 'CLEAR_REPORTS') {
    reportedScams = [];
    chrome.storage.local.set({ reportedScams: [] });
    updateBadge();
    sendResponse({ success: true });
    return true;
  }

  if (message.type === 'UPDATE_SETTINGS') {
    settings = { ...settings, ...message.settings };
    chrome.storage.local.set({ settings: settings });
    sendResponse({ success: true });
    return true;
  }

  if (message.type === 'GET_SETTINGS') {
    sendResponse({ settings: settings });
    return true;
  }
});

/**
 * Handle scam report from content script
 */
function handleScamReport(data, sender) {
  const report = {
    id: generateReportId(),
    ...data,
    tabId: sender.tab?.id,
    reportedAt: new Date().toISOString()
  };

  // Add to reports list
  reportedScams.unshift(report);

  // Keep only last 100 reports
  if (reportedScams.length > 100) {
    reportedScams = reportedScams.slice(0, 100);
  }

  // Save to storage
  chrome.storage.local.set({ reportedScams: reportedScams });

  // Update badge
  updateBadge();

  // Show notification if enabled
  if (settings.notifications) {
    showNotification(report);
  }

  // Auto-report to Etsy if enabled
  if (settings.autoReport) {
    submitReportToEtsy(report);
  }

  console.log('Scam reported:', report);
}

/**
 * Generate unique report ID
 */
function generateReportId() {
  return `scam_${Date.now()}_${Math.random().toString(36).substr(2, 9)}`;
}

/**
 * Update extension badge with threat count
 */
function updateBadge() {
  const count = reportedScams.length;
  const badgeText = count > 99 ? '99+' : count.toString();

  chrome.action.setBadgeText({ text: badgeText });

  // Change color based on threat level
  if (count === 0) {
    chrome.action.setBadgeBackgroundColor({ color: '#28a745' });
  } else if (count < 5) {
    chrome.action.setBadgeBackgroundColor({ color: '#ffc107' });
  } else {
    chrome.action.setBadgeBackgroundColor({ color: '#dc3545' });
  }
}

/**
 * Show notification for detected scam
 */
function showNotification(report) {
  chrome.notifications.create({
    type: 'basic',
    iconUrl: 'icons/icon128.png',
    title: '⚠️ Scam Link Detected!',
    message: `Suspicious link blocked: ${report.url.substring(0, 50)}...\nRisk Score: ${report.score}/10`,
    priority: 2,
    requireInteraction: false
  });
}

/**
 * Submit report to Etsy (simulated)
 * In a real implementation, this would integrate with Etsy's reporting API
 */
async function submitReportToEtsy(report) {
  try {
    console.log('Auto-reporting to Etsy:', report);

    // Note: Etsy doesn't have a public API for reporting scams
    // In a production version, you would:
    // 1. Guide users to manually report via Etsy's report button
    // 2. Or integrate with Etsy if they provide an API
    // 3. Or submit to a centralized scam database

    // For now, we'll log the report and store it locally
    const reportLog = {
      reportId: report.id,
      url: report.url,
      timestamp: report.reportedAt,
      status: 'logged',
      method: 'automatic'
    };

    // Save to submission log
    chrome.storage.local.get(['submissionLog'], (result) => {
      const log = result.submissionLog || [];
      log.push(reportLog);
      chrome.storage.local.set({ submissionLog: log });
    });

    return { success: true, reportId: report.id };

  } catch (error) {
    console.error('Error submitting report:', error);
    return { success: false, error: error.message };
  }
}

/**
 * Get statistics
 */
async function getStatistics() {
  return new Promise((resolve) => {
    chrome.storage.local.get(['stats', 'reportedScams', 'submissionLog'], (result) => {
      const stats = result.stats || { linksScanned: 0, threatsDetected: 0, reportsSubmitted: 0 };
      const reports = result.reportedScams || [];
      const submissions = result.submissionLog || [];

      resolve({
        ...stats,
        totalReports: reports.length,
        totalSubmissions: submissions.length,
        lastReport: reports[0]?.reportedAt || null
      });
    });
  });
}

/**
 * Periodic cleanup of old reports (run daily)
 */
function cleanupOldReports() {
  const thirtyDaysAgo = Date.now() - (30 * 24 * 60 * 60 * 1000);

  reportedScams = reportedScams.filter(report => {
    const reportTime = new Date(report.reportedAt).getTime();
    return reportTime > thirtyDaysAgo;
  });

  chrome.storage.local.set({ reportedScams: reportedScams });
  updateBadge();
}

// Run cleanup daily
setInterval(cleanupOldReports, 24 * 60 * 60 * 1000);
