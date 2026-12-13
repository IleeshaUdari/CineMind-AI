import json
import os
import requests
import streamlit as st

API_BASE_URL = os.getenv("MOVIE_AI_API_URL", "http://127.0.0.1:8000")

st.set_page_config(
    page_title="CineMind AI — Film Analysis & Discovery Studio",
    page_icon="🎬",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ---------------------------------------------------------------------------
# Custom Cinema-Noir Glassmorphic CSS
# ---------------------------------------------------------------------------
st.markdown(
    """
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Cinzel:wght@600;700&family=Inter:wght@300;400;500;600;700&display=swap');

    .stApp {
        background: radial-gradient(circle at top right, #1a1f2e 0%, #0b0e14 55%, #07090d 100%);
        color: #e8ecf2;
        font-family: 'Inter', sans-serif;
    }

    /* Consistent dark sidebar */
    [data-testid="stSidebar"] {
        background: #0f131c !important;
        border-right: 1px solid rgba(245, 197, 24, 0.15);
    }
    [data-testid="stSidebar"] * {
        color: #e2e8f0;
    }

    /* Labels & captions */
    label, .stMarkdown p, .stCaption {
        color: #cbd5e1 !important;
    }

    /* Text inputs & text areas */
    input, textarea {
        background-color: #161b26 !important;
        color: #f8fafc !important;
        border: 1px solid rgba(245, 197, 24, 0.3) !important;
        border-radius: 10px !important;
    }

    /* Tabs visibility */
    button[data-baseweb="tab"] {
        color: #94a3b8 !important;
        font-weight: 600 !important;
        font-size: 1rem !important;
    }
    button[data-baseweb="tab"][aria-selected="true"] {
        color: #f5c518 !important;
    }

    /* Secondary buttons (Quick-picks, history, etc.) */
    .stButton > button[kind="secondary"] {
        background: rgba(255, 255, 255, 0.06) !important;
        color: #f8fafc !important;
        border: 1px solid rgba(245, 197, 24, 0.35) !important;
        border-radius: 10px !important;
        font-weight: 500 !important;
        transition: all 0.2s ease !important;
    }
    .stButton > button[kind="secondary"]:hover {
        background: rgba(245, 197, 24, 0.18) !important;
        border-color: #f5c518 !important;
        color: #ffffff !important;
        transform: translateY(-1px);
    }

    /* Primary buttons */
    .stButton > button[kind="primary"] {
        background: linear-gradient(135deg, #f5c518 0%, #d9a404 100%) !important;
        color: #0b0e14 !important;
        font-weight: 700 !important;
        border: none !important;
        border-radius: 10px !important;
    }
    .stButton > button[kind="primary"]:hover {
        filter: brightness(1.08);
        transform: translateY(-1px);
    }

    /* Hide default Streamlit branding */
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}

    .hero-title {
        font-family: 'Cinzel', serif;
        font-size: 2.7rem;
        font-weight: 700;
        background: linear-gradient(90deg, #f5c518 0%, #ffe066 45%, #ffffff 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        margin-bottom: 0.2rem;
        letter-spacing: 0.5px;
    }

    .hero-subtitle {
        color: #9aa5b8;
        font-size: 1.05rem;
        margin-bottom: 1.5rem;
    }

    .glass-card {
        background: rgba(20, 25, 35, 0.78);
        border: 1px solid rgba(245, 197, 24, 0.18);
        border-radius: 14px;
        padding: 1.35rem 1.5rem;
        margin-bottom: 1rem;
        box-shadow: 0 8px 28px rgba(0, 0, 0, 0.35);
        backdrop-filter: blur(10px);
        transition: transform 0.2s ease, border-color 0.2s ease;
    }

    .glass-card:hover {
        border-color: rgba(245, 197, 24, 0.45);
        transform: translateY(-2px);
    }

    .movie-banner {
        background: linear-gradient(135deg, rgba(245, 197, 24, 0.12) 0%, rgba(20, 25, 35, 0.92) 60%);
        border: 1px solid rgba(245, 197, 24, 0.35);
        border-radius: 16px;
        padding: 1.75rem;
        margin-bottom: 1.25rem;
        box-shadow: 0 12px 36px rgba(0, 0, 0, 0.45);
    }

    .movie-title-lg {
        font-family: 'Cinzel', serif;
        font-size: 2rem;
        font-weight: 700;
        color: #ffffff;
        margin: 0;
    }

    .movie-meta {
        color: #f5c518;
        font-size: 0.98rem;
        font-weight: 500;
        margin-top: 0.3rem;
        margin-bottom: 0.9rem;
    }

    .pill {
        display: inline-block;
        padding: 0.25rem 0.75rem;
        margin: 0.2rem 0.35rem 0.2rem 0;
        border-radius: 999px;
        font-size: 0.8rem;
        font-weight: 500;
        background: rgba(245, 197, 24, 0.14);
        color: #f5c518;
        border: 1px solid rgba(245, 197, 24, 0.32);
    }

    .pill-blue {
        background: rgba(56, 189, 248, 0.12);
        color: #7dd3fc;
        border: 1px solid rgba(56, 189, 248, 0.3);
    }

    .section-header {
        font-size: 1.15rem;
        font-weight: 600;
        color: #f5c518;
        margin-bottom: 0.75rem;
        display: flex;
        align-items: center;
        gap: 0.45rem;
    }

    .question-box {
        background: rgba(255, 255, 255, 0.03);
        border-left: 3px solid #f5c518;
        padding: 0.85rem 1.1rem;
        border-radius: 0 10px 10px 0;
        margin-bottom: 0.65rem;
        color: #dbe2ee;
        font-size: 0.96rem;
    }

    .status-ok {
        color: #4ade80;
        font-weight: 600;
    }

    .status-err {
        color: #f87171;
        font-weight: 600;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

# ---------------------------------------------------------------------------
# Session State
# ---------------------------------------------------------------------------
if "analysis_result" not in st.session_state:
    st.session_state.analysis_result = None
if "find_result" not in st.session_state:
    st.session_state.find_result = None
if "history" not in st.session_state:
    st.session_state.history = []
if "movie_input" not in st.session_state:
    st.session_state.movie_input = ""
if "desc_input" not in st.session_state:
    st.session_state.desc_input = ""


def check_backend_health() -> bool:
    try:
        resp = requests.get(f"{API_BASE_URL}/health", timeout=2)
        return resp.status_code == 200
    except requests.RequestException:
        return False


def call_analyze_api(movie_name: str):
    resp = requests.post(
        f"{API_BASE_URL}/movies/analyze",
        json={"movie": movie_name},
        timeout=120,
    )
    resp.raise_for_status()
    return resp.json()


def call_find_api(description: str):
    resp = requests.post(
        f"{API_BASE_URL}/movies/find",
        json={"description": description},
        timeout=120,
    )
    resp.raise_for_status()
    return resp.json()


def run_analysis(movie_name: str):
    if not movie_name.strip():
        st.warning("Please enter a movie title first.")
        return
    with st.spinner(f"🎬 Analyzing **{movie_name}** with AI Film Critic..."):
        try:
            data = call_analyze_api(movie_name.strip())
            st.session_state.analysis_result = data
            title = data.get("title", movie_name.strip())
            if title not in st.session_state.history:
                st.session_state.history.insert(0, title)
                st.session_state.history = st.session_state.history[:8]
        except requests.exceptions.ConnectionError:
            st.error("Cannot connect to FastAPI backend. Make sure `uvicorn main:app` is running.")
        except requests.HTTPError as exc:
            st.error(f"Backend error: {exc.response.text if exc.response else exc}")
        except Exception as exc:
            st.error(f"Unexpected error: {exc}")


def analysis_to_markdown(data: dict) -> str:
    lines = [
        f"# {data.get('title', 'Movie')} ({data.get('year', '')})",
        f"**Director:** {data.get('director', 'N/A')}",
        f"**Genres:** {', '.join(data.get('genres', []))}",
        "",
        "## Overview",
        data.get("overview", ""),
        "",
        "## Key Themes",
        *[f"- {t}" for t in data.get("themes", [])],
        "",
        "## Film Studies Topics",
        *[f"- {t}" for t in data.get("interesting_topics", [])],
        "",
        "## Context Movies (Influences & Style)",
        *[
            f"- **{m.get('title')} ({m.get('year')})** — dir. {m.get('director')}: {m.get('connection')}"
            for m in data.get("context_movies", [])
        ],
        "",
        "## Similar Movies",
        *[
            f"- **{m.get('title')} ({m.get('year')})** — dir. {m.get('director')}: {m.get('connection')}"
            for m in data.get("similar_movies", [])
        ],
        "",
        "## Deeper Critical Questions",
        *[f"1. {q}" for q in data.get("deeper_questions", [])],
    ]
    return "\n".join(lines)


# ---------------------------------------------------------------------------
# Sidebar
# ---------------------------------------------------------------------------
with st.sidebar:
    st.markdown("### 🎥 CineMind Studio")
    backend_ok = check_backend_health()
    if backend_ok:
        st.markdown('<span class="status-ok">● FastAPI Backend Online</span>', unsafe_allow_html=True)
    else:
        st.markdown('<span class="status-err">● FastAPI Backend Offline</span>', unsafe_allow_html=True)
        st.caption(f"Expected at `{API_BASE_URL}`")

    st.divider()
    st.markdown("#### 🕒 Recent Analyses")
    if st.session_state.history:
        for item in st.session_state.history:
            if st.button(f"🎞️ {item}", key=f"hist_{item}", use_container_width=True):
                st.session_state.movie_input = item
                run_analysis(item)
    else:
        st.caption("No movies analyzed yet in this session.")

    st.divider()
    st.markdown("#### ⚙️ Architecture")
    st.caption(
        "**Frontend:** Streamlit\n\n"
        "**Backend:** FastAPI + Pydantic\n\n"
        "**AI Engine:** LangChain + Ollama (`llama3.2`)"
    )

# ---------------------------------------------------------------------------
# Main Hero Header
# ---------------------------------------------------------------------------
st.markdown('<div class="hero-title">🎬 CineMind AI</div>', unsafe_allow_html=True)
st.markdown(
    '<div class="hero-subtitle">Intelligent Film Studies, Contextual Cinema Discovery & Mystery Movie Finder</div>',
    unsafe_allow_html=True,
)

tab_analyze, tab_find = st.tabs(["🎬 Deep Film Analysis", "🔍 Mystery Movie Finder"])

# ===========================================================================
# TAB 1: DEEP FILM ANALYSIS
# ===========================================================================
with tab_analyze:
    col_in, col_btn = st.columns([4, 1], vertical_alignment="bottom")
    with col_in:
        movie_query = st.text_input(
            "Enter a movie title to analyze",
            value=st.session_state.movie_input,
            placeholder="e.g., Inception, Parasite, Blade Runner 2049, Spirited Away...",
            key="movie_text_input",
        )
    with col_btn:
        analyze_clicked = st.button("✨ Analyze Film", type="primary", use_container_width=True)

    st.caption("Quick-pick classics for instant demo:")
    quick_movies = ["Inception", "Parasite", "Interstellar", "The Godfather", "Spirited Away", "Blade Runner 2049"]
    q_cols = st.columns(len(quick_movies))
    for idx, qm in enumerate(quick_movies):
        if q_cols[idx].button(qm, key=f"qp_{qm}", use_container_width=True):
            st.session_state.movie_input = qm
            run_analysis(qm)
            st.rerun()

    if analyze_clicked:
        st.session_state.movie_input = movie_query
        run_analysis(movie_query)

    data = st.session_state.analysis_result
    if not data:
        st.markdown(
            """
            <div class="glass-card" style="margin-top: 1rem;">
                <div class="section-header">👋 Welcome! How to Use CineMind AI</div>
                <p style="color: #cbd5e1; margin-bottom: 1rem;">
                    New here? Get a complete film-studies breakdown in seconds:
                </p>
                <div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(220px, 1fr)); gap: 1rem;">
                    <div style="background: rgba(255,255,255,0.04); padding: 1rem; border-radius: 10px; border: 1px solid rgba(255,255,255,0.08);">
                        <div style="color: #f5c518; font-weight: 600; margin-bottom: 0.35rem;">1️⃣ Enter or Pick a Movie</div>
                        <div style="color: #94a3b8; font-size: 0.9rem;">Type any film title above or click one of the quick-pick classics.</div>
                    </div>
                    <div style="background: rgba(255,255,255,0.04); padding: 1rem; border-radius: 10px; border: 1px solid rgba(255,255,255,0.08);">
                        <div style="color: #f5c518; font-weight: 600; margin-bottom: 0.35rem;">2️⃣ Explore Deep Insights</div>
                        <div style="color: #94a3b8; font-size: 0.9rem;">View themes, film-studies topics, influences, and critical-thinking questions.</div>
                    </div>
                    <div style="background: rgba(255,255,255,0.04); padding: 1rem; border-radius: 10px; border: 1px solid rgba(255,255,255,0.08);">
                        <div style="color: #f5c518; font-weight: 600; margin-bottom: 0.35rem;">3️⃣ Forgot a Movie Title?</div>
                        <div style="color: #94a3b8; font-size: 0.9rem;">Switch to the <strong>🔍 Mystery Movie Finder</strong> tab and describe what you remember!</div>
                    </div>
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )
    if data:
        genres_html = "".join(f'<span class="pill">{g}</span>' for g in data.get("genres", []))
        st.markdown(
            f"""
            <div class="movie-banner">
                <div class="movie-title-lg">{data.get("title", "Unknown Title")}</div>
                <div class="movie-meta">📅 {data.get("year", "N/A")} &nbsp;|&nbsp; 🎬 Directed by {data.get("director", "N/A")}</div>
                <div style="margin-bottom: 0.9rem;">{genres_html}</div>
                <p style="color: #d6deeb; line-height: 1.65; margin: 0;">{data.get("overview", "")}</p>
            </div>
            """,
            unsafe_allow_html=True,
        )

        # Themes & Film Studies Topics
        c1, c2 = st.columns(2)
        with c1:
            themes_items = "".join(f'<span class="pill">{t}</span>' for t in data.get("themes", []))
            st.markdown(
                f"""
                <div class="glass-card">
                    <div class="section-header">🎭 Core Themes</div>
                    <div>{themes_items or "No themes listed."}</div>
                </div>
                """,
                unsafe_allow_html=True,
            )
        with c2:
            topics_items = "".join(f'<span class="pill pill-blue">{t}</span>' for t in data.get("interesting_topics", []))
            st.markdown(
                f"""
                <div class="glass-card">
                    <div class="section-header">🎓 Film Studies Topics</div>
                    <div>{topics_items or "No topics listed."}</div>
                </div>
                """,
                unsafe_allow_html=True,
            )

        # Context Movies & Similar Movies
        st.markdown('<div class="section-header" style="margin-top: 0.5rem;">🎞️ Context Movies (Influences & Style)</div>', unsafe_allow_html=True)
        ctx_movies = data.get("context_movies", [])
        if ctx_movies:
            ctx_cols = st.columns(min(len(ctx_movies), 3))
            for i, m in enumerate(ctx_movies):
                with ctx_cols[i % len(ctx_cols)]:
                    st.markdown(
                        f"""
                        <div class="glass-card">
                            <div style="font-weight: 600; font-size: 1.05rem; color: #ffffff;">{m.get("title")} ({m.get("year")})</div>
                            <div style="color: #f5c518; font-size: 0.85rem; margin-bottom: 0.55rem;">Dir. {m.get("director")}</div>
                            <div style="color: #cbd5e1; font-size: 0.9rem; line-height: 1.5;">{m.get("connection")}</div>
                        </div>
                        """,
                        unsafe_allow_html=True,
                    )
                    if st.button(f"Analyze {m.get('title')} →", key=f"ctx_btn_{i}_{m.get('title')}", use_container_width=True):
                        st.session_state.movie_input = m.get("title")
                        run_analysis(m.get("title"))
                        st.rerun()

        st.markdown('<div class="section-header" style="margin-top: 0.75rem;">🍿 Similar Movies</div>', unsafe_allow_html=True)
        sim_movies = data.get("similar_movies", [])
        if sim_movies:
            sim_cols = st.columns(min(len(sim_movies), 3))
            for i, m in enumerate(sim_movies):
                with sim_cols[i % len(sim_cols)]:
                    st.markdown(
                        f"""
                        <div class="glass-card">
                            <div style="font-weight: 600; font-size: 1.05rem; color: #ffffff;">{m.get("title")} ({m.get("year")})</div>
                            <div style="color: #7dd3fc; font-size: 0.85rem; margin-bottom: 0.55rem;">Dir. {m.get("director")}</div>
                            <div style="color: #cbd5e1; font-size: 0.9rem; line-height: 1.5;">{m.get("connection")}</div>
                        </div>
                        """,
                        unsafe_allow_html=True,
                    )
                    if st.button(f"Analyze {m.get('title')} →", key=f"sim_btn_{i}_{m.get('title')}", use_container_width=True):
                        st.session_state.movie_input = m.get("title")
                        run_analysis(m.get("title"))
                        st.rerun()

        # Deeper Questions
        st.markdown('<div class="section-header" style="margin-top: 0.75rem;">🧠 Deeper Critical-Thinking Questions</div>', unsafe_allow_html=True)
        for idx, q in enumerate(data.get("deeper_questions", []), start=1):
            st.markdown(f'<div class="question-box"><strong>Q{idx}.</strong> {q}</div>', unsafe_allow_html=True)

        # Export options
        st.divider()
        dl1, dl2, _ = st.columns([1, 1, 3])
        with dl1:
            st.download_button(
                "📄 Download Markdown Notes",
                data=analysis_to_markdown(data),
                file_name=f"{data.get('title', 'movie').replace(' ', '_')}_analysis.md",
                mime="text/markdown",
                use_container_width=True,
            )
        with dl2:
            st.download_button(
                "🧾 Download JSON",
                data=json.dumps(data, indent=2),
                file_name=f"{data.get('title', 'movie').replace(' ', '_')}_analysis.json",
                mime="application/json",
                use_container_width=True,
            )

# ===========================================================================
# TAB 2: MYSTERY MOVIE FINDER
# ===========================================================================
with tab_find:
    st.markdown("Describe a scene, plot twist, character, or vibe you remember — AI will identify the film.")
    desc_query = st.text_area(
        "What do you remember about the movie?",
        value=st.session_state.desc_input,
        height=120,
        placeholder="e.g., A poor family slowly infiltrates a wealthy household by pretending to be tutors and drivers...",
    )

    sample_prompts = [
        "A man trapped in a simulated reality discovers he can bend the rules after taking a red pill.",
        "Thieves enter people's dreams to plant an idea in a CEO's mind using a spinning top.",
        "A young girl's parents turn into pigs after eating food at an abandoned spirit theme park.",
    ]
    st.caption("Try a sample memory:")
    sp_cols = st.columns(3)
    for i, sp in enumerate(sample_prompts):
        if sp_cols[i].button(f"Sample {i+1}", key=f"sp_{i}", help=sp, use_container_width=True):
            st.session_state.desc_input = sp
            st.rerun()

    if st.button("🔎 Identify Movie", type="primary"):
        if len(desc_query.strip()) < 10:
            st.warning("Please enter at least 10 characters describing the movie.")
        else:
            st.session_state.desc_input = desc_query
            with st.spinner("🔍 Searching cinema memory..."):
                try:
                    st.session_state.find_result = call_find_api(desc_query.strip())
                except requests.exceptions.ConnectionError:
                    st.error("Cannot connect to FastAPI backend. Make sure `uvicorn main:app` is running.")
                except requests.HTTPError as exc:
                    st.error(f"Backend error: {exc.response.text if exc.response else exc}")
                except Exception as exc:
                    st.error(f"Unexpected error: {exc}")

    f_data = st.session_state.find_result
    if f_data:
        st.markdown(
            f"""
            <div class="movie-banner">
                <div class="movie-title-lg">🎯 {f_data.get("title", "Unknown")} ({f_data.get("year", "N/A")})</div>
                <div class="movie-meta">Confidence: {f_data.get("confidence", "N/A")}</div>
                <p style="color: #d6deeb; line-height: 1.65; margin: 0;">{f_data.get("reason", "")}</p>
            </div>
            """,
            unsafe_allow_html=True,
        )
        if st.button(f"✨ Run Full Deep Analysis on {f_data.get('title')}", type="primary"):
            st.session_state.movie_input = f_data.get("title")
            run_analysis(f_data.get("title"))
            st.info("Analysis ready! Switch to the **🎬 Deep Film Analysis** tab to view it.")

        sim_list = f_data.get("similar_movies", [])
        if sim_list:
            st.markdown('<div class="section-header">🍿 Similar Movies You Might Also Mean</div>', unsafe_allow_html=True)
            s_cols = st.columns(min(len(sim_list), 4))
            for idx, sm in enumerate(sim_list):
                with s_cols[idx % len(s_cols)]:
                    st.markdown(f'<div class="glass-card" style="text-align:center;"><strong>{sm}</strong></div>', unsafe_allow_html=True)
