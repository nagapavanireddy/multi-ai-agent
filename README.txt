AI-Service-Platform
====================

Structure:
- frontend/ : AngularJS single-page dashboard (index.html)
- backend/  : Independent Python Flask microservices for each agent + an optional gateway

Run instructions (development):
1. Install Python dependencies for each agent and gateway:
   cd backend/health_agent
   python -m venv venv
   source venv/bin/activate   # or venv\Scripts\activate on Windows
   pip install -r requirements.txt
   python app.py

   Repeat for education_agent and finance_agent (they run on ports 5001 and 5002).

2. Start gateway (optional) which proxies requests on port 5050:
   cd backend/gateway
   pip install -r requirements.txt
   python app.py

3. Serve frontend:
   - Option A: Open frontend/index.html directly in browser (requires internet for Angular CDN).
   - Option B: Serve via a static server:
       python -m http.server 8000
     then open http://localhost:8000/frontend/index.html

Notes:
- The frontend is configured to call the gateway at http://localhost:5050 by default. If you don't run the gateway, update frontend/app/config.js to set API_CONFIG.gateway = null to call agents directly.
- Icons are simple SVG placeholders. Replace assets/images/icons/*.png with your graphic assets.