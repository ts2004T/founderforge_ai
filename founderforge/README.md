# FounderForge AI MVP

FounderForge AI is a fullstack hackathon-ready startup incubator platform that converts raw startup ideas into validated, branded, and launch-ready blueprints using an AI agent swarm.

## Features
- Validation Agent: fit, market potential, risks, competitors, USP
- Product Architect Agent: MVP, roadmap, monetization, stack
- Brand Designer Agent: name, tagline, identity, personality
- Marketing Strategist Agent: channels, launch strategy, growth loops
- Blueprint history persisted to MongoDB
- Premium dark-mode SaaS interface with progress tracker
- Placeholder actions: Export Blueprint, Pitch Deck

## Agent Swarm Theme
FounderForge simulates specialized AI experts operating in sequence to produce a startup operating brief: Validate → Build → Brand → Launch.

## Tech Stack
- Frontend: React + Vite + Tailwind CSS
- Backend: FastAPI (Python)
- Database: MongoDB (PyMongo)
- AI: OpenAI-compatible Chat Completions endpoint with fallback mock outputs

## Project Structure
- `frontend/` React UI
- `backend/` FastAPI APIs + agent modules

## Installation
### Backend
```bash
cd backend
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

Create `.env` in `backend/`:
```env
OPENAI_API_KEY=
OPENAI_BASE_URL=https://api.openai.com/v1
OPENAI_MODEL=gpt-4o-mini
MONGO_URI=mongodb://localhost:27017
MONGO_DB=founderforge
```

Run backend:
```bash
uvicorn main:app --reload --port 8000
```

### Frontend
```bash
cd frontend
npm install
npm run dev
```

Optional `.env` in `frontend/`:
```env
VITE_API_URL=http://localhost:8000/api
```

## Demo Flow
1. Open UI and click **Start Building**.
2. Enter startup idea + context.
3. Click **Generate Blueprint**.
4. Review outputs in Validation/Product/Branding/Marketing tabs.
5. Use placeholder **Export Blueprint** and **Pitch Deck** buttons during demo.

## Deployment Notes
- Frontend can deploy to Vercel/Netlify.
- Backend can deploy to Render/Fly/Azure App Service.
- Set environment variables for API and MongoDB connection.
