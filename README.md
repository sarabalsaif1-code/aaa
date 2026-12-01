# Dealer Evaluation (starter project)

This project contains three services:
- `product-details`: Python Flask API for product details
- `dealer-pricing`: Node.js Express API for dealer pricing
- `frontend`: static Dealer Evaluation UI

## Run locally
1. Start Product Details:
   ```bash
   cd product-details && python3 -m venv .venv && source .venv/bin/activate
   pip install -r requirements.txt && python app.py
   ```
2. Start Dealer Pricing in another terminal:
   ```bash
   cd dealer-pricing && npm install && npm start
   ```
3. Open `frontend/index.html` in a browser (or serve it with a static web server).

The frontend API URLs are set in `frontend/index.html`. Replace the placeholder deployed URLs with your actual Code Engine URLs for the lab.

These are working starter files, not proof of deployment to IBM Cloud Code Engine.
