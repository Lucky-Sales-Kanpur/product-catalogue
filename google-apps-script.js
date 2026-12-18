// ═══════════════════════════════════════════════════════════
//  Lucky Sales — Google Apps Script (paste into Google)
//  This receives form submissions and saves them to a Sheet
// ═══════════════════════════════════════════════════════════

function doPost(e) {
  var sheet = SpreadsheetApp.getActiveSpreadsheet().getActiveSheet();
  var data = JSON.parse(e.postData.contents);

  // Add header row if sheet is empty
  if (sheet.getLastRow() === 0) {
    sheet.appendRow([
      'Timestamp',
      'Name',
      'Contact',
      'Email',
      'Shop / Business',
      'City',
      'Message',
      'WhatsApp To'
    ]);
    // Bold the header
    sheet.getRange(1, 1, 1, 8).setFontWeight('bold');
  }

  // Append the data
  sheet.appendRow([
    data.timestamp || new Date().toLocaleString('en-IN', { timeZone: 'Asia/Kolkata' }),
    data.name || '',
    data.contact || '',
    data.email || '',
    data.shop || '',
    data.city || '',
    data.message || '',
    data.whatsapp_to || ''
  ]);

  return ContentService
    .createTextOutput(JSON.stringify({ status: 'ok' }))
    .setMimeType(ContentService.MimeType.JSON);
}

function doGet(e) {
  return ContentService
    .createTextOutput('Lucky Sales Enquiry backend is running!')
    .setMimeType(ContentService.MimeType.TEXT);
}
