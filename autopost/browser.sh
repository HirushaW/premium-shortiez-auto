#!/usr/bin/env bash
# Install the drawing browser (Chromium for Playwright) on a GitHub machine. GitHub's machines already have the system
# libraries it needs, so the slow package mirror is only used when the browser really does not start.
npm ci --no-audit --no-fund || exit 1
starts() { timeout 40 node -e "require('playwright').chromium.launch().then(b => b.close()).catch(e => { console.error(String(e).slice(0, 400)); process.exit(1); })"; }
for try in 1 2 3; do
  timeout -k 10 120 npx playwright install chromium && starts && exit 0
  echo "browser try $try failed"
  timeout -k 10 150 npx playwright install-deps chromium && starts && exit 0
  sudo dpkg --configure -a
done
echo "::error::could not install the browser"; exit 1
