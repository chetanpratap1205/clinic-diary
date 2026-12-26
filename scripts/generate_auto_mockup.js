const { chromium } = require('playwright');
const fs = require('fs');

const html = `
<!DOCTYPE html>
<html>
<head>
<meta charset='utf-8'>
<style>
  body {
    margin: 0;
    width: 1440px;
    height: 810px;
    background: #090E1A;
    font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
    color: #F8FAFC;
    display: flex;
    flex-direction: column;
    padding: 36px 48px;
    box-sizing: border-box;
  }
  .navbar {
    display: flex;
    justify-content: space-between;
    align-items: center;
    border-bottom: 1px solid #1E293B;
    padding-bottom: 20px;
  }
  .brand {
    font-size: 26px;
    font-weight: 800;
    letter-spacing: -0.5px;
    display: flex;
    align-items: center;
    gap: 12px;
  }
  .badge {
    background: rgba(14, 165, 233, 0.15);
    color: #38BDF8;
    border: 1px solid rgba(14, 165, 233, 0.4);
    font-size: 13px;
    padding: 4px 12px;
    border-radius: 999px;
    font-weight: 700;
  }
  .status-pill {
    background: #10B981;
    color: #022C22;
    padding: 6px 16px;
    border-radius: 20px;
    font-size: 13px;
    font-weight: 800;
  }
  .hero {
    margin-top: 32px;
    display: grid;
    grid-template-columns: 2fr 1fr;
    gap: 28px;
    flex: 1;
  }
  .main-card {
    background: #111A2E;
    border: 1px solid #1E293B;
    border-radius: 16px;
    padding: 24px;
    display: flex;
    flex-direction: column;
    gap: 16px;
  }
  .card-title {
    font-size: 15px;
    font-weight: 700;
    color: #94A3B8;
    letter-spacing: 0.5px;
  }
  .job-row {
    background: #182238;
    border-radius: 12px;
    padding: 16px 20px;
    display: flex;
    justify-content: space-between;
    align-items: center;
    border-left: 4px solid #38BDF8;
  }
  .job-veh {
    font-size: 17px;
    font-weight: 700;
    color: #FFFFFF;
  }
  .job-desc {
    font-size: 13px;
    color: #94A3B8;
    margin-top: 4px;
  }
  .side-card {
    display: flex;
    flex-direction: column;
    gap: 18px;
  }
  .metric-box {
    background: #111A2E;
    border: 1px solid #1E293B;
    border-radius: 16px;
    padding: 22px;
  }
  .metric-num {
    font-size: 34px;
    font-weight: 800;
    color: #38BDF8;
    margin-top: 6px;
  }
</style>
</head>
<body>
  <div class='navbar'>
    <div class='brand'>
      <span>SHYAM AUTOMOTIVE</span>
      <span class='badge'>WORKSHOP OS</span>
    </div>
    <div class='status-pill'>8 BAYS ACTIVE</div>
  </div>
  <div class='hero'>
    <div class='main-card'>
      <div class='card-title'>ACTIVE VEHICLE JOB CARDS & BAY STATUS</div>
      <div class='job-row' style='border-left-color: #10B981;'>
        <div>
          <div class='job-veh'>Toyota Fortuner 4x4 (CG-04-MB-4412)</div>
          <div class='job-desc'>Bay 01 · 60,000 KM Major Service · Brake Pad Replacement & Differential Flush</div>
        </div>
        <div style='background: rgba(16, 185, 129, 0.2); color: #34D399; padding: 6px 14px; border-radius: 8px; font-weight: 700; font-size: 13px;'>Parts Approved</div>
      </div>
      <div class='job-row' style='border-left-color: #F59E0B;'>
        <div>
          <div class='job-veh'>Hyundai Creta SX (CG-04-NA-8890)</div>
          <div class='job-desc'>Bay 03 · AC Compressor Overhaul · Awaiting Customer Estimate Approval</div>
        </div>
        <div style='background: rgba(245, 158, 11, 0.2); color: #FBBF24; padding: 6px 14px; border-radius: 8px; font-weight: 700; font-size: 13px;'>WhatsApp Sent</div>
      </div>
      <div class='job-row' style='border-left-color: #38BDF8;'>
        <div>
          <div class='job-veh'>Mahindra Scorpio-N (CG-07-BL-1022)</div>
          <div class='job-desc'>Bay 05 · Suspension Bushing & Wheel Alignment · Technician: Rajesh K.</div>
        </div>
        <div style='background: rgba(56, 189, 248, 0.2); color: #38BDF8; padding: 6px 14px; border-radius: 8px; font-weight: 700; font-size: 13px;'>In Progress</div>
      </div>
    </div>
    <div class='side-card'>
      <div class='metric-box'>
        <div style='color: #94A3B8; font-size: 13px; font-weight: 700; text-transform: uppercase;'>Today's Workshop Revenue</div>
        <div class='metric-num'>₹1,42,800</div>
        <div style='color: #10B981; font-size: 13px; margin-top: 4px; font-weight: 600;'>+18.4% vs last week average</div>
      </div>
      <div class='metric-box'>
        <div style='color: #94A3B8; font-size: 13px; font-weight: 700; text-transform: uppercase;'>Parts Inventory Leakage</div>
        <div class='metric-num' style='color: #10B981;'>0.0%</div>
        <div style='color: #94A3B8; font-size: 13px; margin-top: 4px;'>100% QR-tagged parts linked to Job Cards</div>
      </div>
    </div>
  </div>
</body>
</html>
`;

(async () => {
  fs.mkdirSync('deck_assets/crops', { recursive: true });
  const browser = await chromium.launch({ headless: true });
  const page = await browser.newPage({ viewport: { width: 1440, height: 810 }, deviceScaleFactor: 2 });
  await page.setContent(html);
  await page.screenshot({ path: 'deck_assets/crops/automotive_card.png' });
  await browser.close();
  console.log('Generated automotive_card.png!');
})();
