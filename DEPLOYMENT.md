# Deployment guide

## Recommended: deploy this Streamlit app as Streamlit
1. Push the complete project folder to a GitHub repository.
2. Visit https://share.streamlit.io/ and sign in with GitHub.
3. Choose **Create app**, select your repository and branch.
4. Set the main file path to `app.py`.
5. Deploy. The official docs describe this GitHub-based workflow: https://docs.streamlit.io/deploy/streamlit-community-cloud/deploy-your-app/deploy

## If Vercel is mandatory
The current app is Streamlit, which runs as a long-lived Python process and uses interactive session/WebSocket behavior. Vercel Functions are request/response serverless functions with execution-duration and payload limits; do not try to launch `streamlit run app.py` inside a Vercel Function.

Use this architecture instead:
- Frontend: Next.js deployed on Vercel.
- Backend: Python FastAPI deployed on Render/Railway or another host that supports a normal Python web service.
- Shared analytics: move/reuse the calculations in `src/analysis.py`.
- Frontend calls backend endpoints such as `/api/market-data?symbol=RELIANCE.NS&period=1y`.
- Set `NEXT_PUBLIC_API_BASE_URL` in Vercel to the backend's HTTPS URL.

Vercel steps:
1. Create a Next.js app: `npx create-next-app@latest frontend`.
2. Build the UI in Next.js and call your FastAPI backend using `fetch`.
3. Deploy FastAPI separately and test its public API URL.
4. Push the repo to GitHub.
5. Import the repo in Vercel and set Root Directory to `frontend`.
6. Add `NEXT_PUBLIC_API_BASE_URL` under Project Settings → Environment Variables.
7. Deploy and test on desktop/mobile.

Official Vercel function limits: https://vercel.com/docs/functions/limitations

## Indian market data
NSE Data & Analytics offers real-time, end-of-day and historical data products. Check licensing and pricing before redistributing data: https://www.nseindia.com/static/market-data/real-time-data-subscription and https://www.nseindia.com/static/nse-data-and-analytics/data-information-vending
