# AI Career Agent

Upload your resume, paste a job description, and see how well you match, which skills you're missing and what to learn next.

![FastAPI](https://img.shields.io/badge/FastAPI-009688?logo=fastapi&logoColor=white)
![Gemini](https://img.shields.io/badge/Google%20Gemini-8E75B2?logo=googlegemini&logoColor=white)
![React](https://img.shields.io/badge/React-20232A?logo=react&logoColor=61DAFB)

## Screenshots

*Results show sample data.*

![Landing page](docs/landing.png)
![Dashboard with match score](docs/overview.png)
![Score breakdown and priority skills](docs/score-breakdown.png)
![Learning roadmap](docs/roadmap.png)

## Features

- Match score for technical skills and tools
- Matched and missing skills (exact names and known aliases)
- Learning roadmap, project idea and next steps from Google Gemini

## Run it locally

You need Python 3.10+, Node.js 20.19+ or 22.12+, and a [Gemini API key](https://aistudio.google.com/apikey).

**Backend**

```bash
git clone https://github.com/Shashank-sketchAl/ai-career-agent.git
cd ai-career-agent
python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env            # then add your Gemini key to .env
cd app
uvicorn api:app --reload
```

**Frontend** (second terminal, from the project folder)

```bash
cd frontend
echo "VITE_API_BASE_URL=http://127.0.0.1:8000" > .env.local
npm install
npm run dev
```

Open `http://localhost:5173`.

> Your resume text is sent to Google's Gemini API. The score is a study guide, not a hiring prediction.
