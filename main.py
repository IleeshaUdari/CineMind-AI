from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from routes.movie_routes import router as movie_router

app = FastAPI(
    title="AI Film Analysis Assistant",
    description="An AI Powered movie analysis and discovery assistant",
    version="1.0.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(movie_router)

@app.get("/")
def root():
    return {"message": "AI FILM ASSISTANT is running"}

@app.get("/health")
def health():
    return {"status": "ok"}