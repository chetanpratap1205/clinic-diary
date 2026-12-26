const { chromium } = require('playwright');
const fs = require('fs');

async function generateDoctorDiaryProof() {
  const dashBase64 = fs.readFileSync('public/assets/Dashboard.png').toString('base64');
  const queueBase64 = fs.readFileSync('public/assets/live_queue.PNG').toString('base64');

  const html = `
<!DOCTYPE html>
<html>
<head>
<meta charset='utf-8'>
<style>
  body {
    margin: 0;
    width: 1440px;
    height: 960px;
    background: #090E1A;
    font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
    color: #F8FAFC;
    display: flex;
    flex-direction: column;
    padding: 32px 36px;
    box-sizing: border-box;
  }
  .header-strip {
    display: flex;
    justify-content: space-between;
    align-items: center;
    border-bottom: 1px solid #1E293B;
    padding-bottom: 16px;
  }
  .title-group {
    display: flex;
    align-items: center;
    gap: 16px;
  }
  .title-group h2 {
    margin: 0;
    font-size: 24px;
    font-weight: 800;
    letter-spacing: -0.5px;
  }
  .badge-live {
    background: #10B981;
    color: #022C22;
    padding: 4px 12px;
    border-radius: 20px;
    font-size: 12px;
    font-weight: 800;
  }
  .device-row {
    display: grid;
    grid-template-columns: 1.4fr 1fr;
    gap: 24px;
    flex: 1;
    margin-top: 24px;
    align-items: stretch;
  }
  .card-frame {
    background: #111A2E;
    border: 1px solid #1E293B;
    border-radius: 16px;
    padding: 16px;
    box-shadow: 0 15px 35px rgba(0,0,0,0.5);
    display: flex;
    flex-direction: column;
    gap: 12px;
  }
  .frame-title {
    font-size: 13px;
    font-weight: 700;
    color: #38BDF8;
    letter-spacing: 0.5px;
    text-transform: uppercase;
  }
  .img-wrap {
    flex: 1;
    border-radius: 10px;
    overflow: hidden;
    border: 1px solid #1E293B;
    background: #000;
    display: flex;
    align-items: center;
    justify-content: center;
  }
  .img-wrap img {
    width: 100%;
    height: 100%;
    object-fit: contain;
    display: block;
  }
</style>
</head>
<body>
  <div class="header-strip">
    <div class="title-group">
      <h2>DOCTOR DIARY CLINIC OS</h2>
      <span class="badge-live">LIVE DEPLOYMENT: PAL CLINIC</span>
    </div>
    <div style="color: #94A3B8; font-size: 14px; font-weight: 600;">doctor.naturexpress.in</div>
  </div>

  <div class="device-row">
    <div class="card-frame">
      <div class="frame-title">Front-Desk Appointments & Clinical Records</div>
      <div class="img-wrap">
        <img src="data:image/png;base64,${dashBase64}" />
      </div>
    </div>

    <div class="card-frame">
      <div class="frame-title">Live Waiting Room Queue & Token Screen</div>
      <div class="img-wrap">
        <img src="data:image/png;base64,${queueBase64}" />
      </div>
    </div>
  </div>
</body>
</html>
  `;

  fs.writeFileSync('deck_assets/doctor_diary_proof.html', html);
  const browser = await chromium.launch({ headless: true });
  const page = await browser.newPage({ viewport: { width: 1440, height: 960 }, deviceScaleFactor: 2 });
  await page.setContent(html);
  await page.waitForTimeout(500);
  await page.screenshot({ path: 'deck_assets/crops/doctor_diary_proof_card.png' });
  await browser.close();
  console.log('Re-generated doctor_diary_proof_card.png with base64!');
}

(async () => {
  await generateDoctorDiaryProof();
})();
