# 🎬 CineMind AI — Movie Discovery & Cinema Intelligence Studio

## AI-Powered Movie Recommendation, Plot Analysis & Entertainment Studio

An AI-powered movie intelligence and recommendation studio built with FastAPI and Streamlit that analyzes viewer mood, genre preferences, and story themes to deliver personalized film recommendations, deep plot insights, and curated watchlists through a modular backend architecture.

The system combines:

- Modular REST API backend developed using Python and FastAPI (`main.py`, `routes/`, `services/`)
- Strict Pydantic request/response schemas and domain models (`schemas/`, `models/`)
- Interactive cinema discovery & recommendation studio built with Streamlit (`app.py`)

---

# 📌 Project Overview

Finding the right movie to watch or exploring deeper narrative themes often becomes frustrating due to:

- Endless scrolling across generic, popularity-biased streaming lists
- Difficulty discovering films based on specific moods, story tropes, or cinematography styles
- Lack of structured plot breakdowns, thematic summaries, and personalized watch suggestions
- Tightly coupled recommendation logic that is hard to scale across web and mobile apps

This system solves movie discovery by combining AI-driven film intelligence with a clean, API-first FastAPI backend and an interactive Streamlit studio.

The recommendation and cinema intelligence output is generated using:

- Modular FastAPI recommendation & analysis endpoints (`routes/` & `main.py`)
- Core AI film reasoning & matching engine (`services/`)
- Pydantic schema validation & structured domain models (`schemas/` & `models/`)
- Interactive Streamlit cinema studio interface (`app.py`)

---

# 🎯 Project Objectives

The objectives of this system are:

- Deliver personalized movie recommendations based on mood, genre, and story preferences
- Generate structured AI cinema insights, plot breakdowns, and thematic comparisons
- Implement a clean, maintainable modular architecture (`routes`, `services`, `schemas`, `models`)
- Eliminate endless manual searching with intelligent film discovery
- Ensure consistent, schema-validated API responses for reliable UI rendering

---

# 🧠 AI & Backend Architecture

## Modular Service Architecture

### FastAPI + Pydantic + Service Layer Separation

The system uses a structured `routes` / `services` / `schemas` / `models` architecture because:

- Isolates HTTP REST endpoints (`routes/`) from AI recommendation and analysis logic (`services/`)
- Enforces strict input and output payload validation via Pydantic (`schemas/`, `models/`)
- Enables the FastAPI backend to serve both Streamlit (`app.py`) and external client applications
- Simplifies extending the engine with new AI models, metadata APIs, and watchlist features

---

# 🔍 Cinema Intelligence & Recommendation Pipeline

The platform processes movie discovery requests across multiple intelligent stages.

## Mood & Preference-Based Film Discovery

Includes:

- Genre, release era, and language filtering
- Mood-driven and story-trope matching (e.g., mind-bending thrillers, cozy dramas, sci-fi classics)
- Similar-movie discovery ("If you liked X, watch Y")
- Curated watchlist suggestions

---

## AI Cinema & Plot Breakdown

Selected films are analyzed to surface structured entertainment insights:

- Concise spoiler-safe plot synopsis
- Core themes, tone, and storytelling style
- Audience fit & "Why You Should Watch" highlights
- Cast, director, and critical context summaries

---

## Schema Validation & Data Reliability

The backend maintains response quality by:

- Validating user queries, filters, and recommendation parameters using Pydantic (`schemas/`)
- Structuring film metadata and AI insight objects cleanly inside `models/`
- Handling external API or LLM inference exceptions gracefully inside `services/`

---

# 🏗 System Architecture

```text
User
 ↓
Streamlit Cinema Studio (app.py)
 ↓
FastAPI Entry & API Routes (main.py → routes/)
 ↓
Pydantic Schema Validation (schemas/ & models/)
 ↓
Cinema Intelligence & Recommendation Engine (services/)
 ↓
LLM & Movie Metadata Processing
 ↓
Structured Recommendations & Film Insights
```

---

# 🖥 User Interface (Streamlit)

The frontend studio was developed using:

## Streamlit

The UI allows movie lovers to explore recommendations and AI cinema insights effortlessly without touching backend code.

Users can:

- Search movies by title, mood, genre, or custom story prompt
- Explore personalized AI-curated movie recommendation cards
- Inspect spoiler-free summaries, themes, and match explanations
- Build and review session watchlists in an intuitive studio layout

---

# ✨ UI Features

## Discovery & Filter Panel

The user can customize:

- Favorite movie reference or custom prompt
- Mood & tone selector
- Genre & era preferences
- Number of recommendations

---

## Recommendation Process

The application:

1. Receives user preferences or movie query in Streamlit (`app.py`)
2. Sends structured request to FastAPI (`main.py` $\rightarrow$ `routes/`)
3. Validates input fields via `schemas/` and `models/`
4. Executes AI film matching and insight generation in `services/`
5. Displays structured movie cards and cinema insights in the UI

---

## Output

The application displays:

- Ranked movie recommendations with match reasoning
- Spoiler-safe plot summaries & thematic tags
- Mood and audience suitability highlights
- Clean, structured movie detail cards

---

# 🛠 Technology Stack

## Programming

- Python

## Backend & API

- FastAPI
- Uvicorn
- Pydantic (`schemas/`, `models/`)

## AI & Recommendation Engine

- LLM Reasoning & Prompt Orchestration (`services/`)
- Content & Mood-Based Recommendation Logic

## Frontend

- Streamlit

## Development Tools

- Visual Studio Code
- Git

---

# 📂 Project Structure

```text
CineMind-AI/
│
├── models/
│     Domain data models for movies, ratings & AI insights
│
├── routes/
│     FastAPI REST API route controllers
│
├── schemas/
│     Pydantic request & response validation schemas
│
├── services/
│     Core AI recommendation & cinema intelligence logic
│
├── app.py
│     Streamlit interactive cinema studio UI
│
├── main.py
│     FastAPI application entry point
│
├── requirements.txt
│     Project dependencies
│
└── README.md
```

---

# ⚙ Installation

## 1. Install dependencies

```bash
pip install -r requirements.txt
```

## 2. Configure environment variables

Set your LLM and movie metadata API keys in a `.env` file or system environment:

```env
OPENAI_API_KEY=your_api_key_here
TMDB_API_KEY=your_tmdb_key_here
```

---

# ▶ Run Application

## Step 1: Start the FastAPI backend

```bash
uvicorn main:app --reload
```

## Step 2: Start the Streamlit frontend

```bash
streamlit run app.py
```

The application will open in your browser.

---

# 🔄 System Workflow

```text
User Mood / Movie Query
        ↓
Streamlit Frontend Request
        ↓
FastAPI Routes & Pydantic Validation
        ↓
AI Recommendation & Insight Service
        ↓
Structured Film Metadata & Reasoning
        ↓
Validated JSON Response
        ↓
Streamlit Cinema Studio Display
```

---

# 📊 System Evaluation

The cinema studio is evaluated using:

## Recommendation Relevance

Verifies that suggested movies align closely with user mood, genre, and reference titles.

---

## Schema & API Reliability

Ensures 100% structured Pydantic validation across all recommendation endpoints.

---

## Response Latency

Measures FastAPI + AI inference turnaround time for real-time movie discovery.

---

# 🌐 Repository Visibility

This is a **Public Repository**.

The source code, FastAPI routes, service layer, Pydantic schemas, and Streamlit cinema studio UI are open for portfolio review and demonstration.

---

# 🚀 Future Improvements

Future upgrades:

- TMDB live poster, trailer, and streaming availability integration
- User accounts with persistent watchlists and viewing history
- Collaborative filtering combined with LLM semantic embeddings
- Group "Movie Night" multi-user preference blending
- Cloud deployment with Docker
- Mobile-responsive progressive web interface

---

# 👨‍💻 Developed By

 FastAPI + Modular Architecture + Streamlit Cinema Studio Built ❤️ by <a href="https://github.com/IleeshaUdari"><strong>M.G.Ileesha Udari Sasmitha</strong></a>
````[cite: 9]
