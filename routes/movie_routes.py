from fastapi import APIRouter, HTTPException

from schemas.movie_requests import MovieAnalysisRequest, MovieFindRequest
from schemas.movie_responses import MovieAnalysisResponses, MovieFindResponse
from services.model_services import analyze_movie, find_movie

router = APIRouter(prefix="/movies", tags=["Movies"])


@router.post("/analyze", response_model=MovieAnalysisResponses)
def analyze(request: MovieAnalysisRequest):
    try:
        result = analyze_movie(request.movie)
        if result is None:
            raise HTTPException(status_code=500, detail="Failed to generate movie analysis.")
        return result
    except HTTPException:
        raise
    except Exception as exc:
        raise HTTPException(status_code=500, detail=f"Analysis failed: {exc}") from exc


@router.post("/find", response_model=MovieFindResponse)
def find(request: MovieFindRequest):
    try:
        result = find_movie(request.description)
        if result is None:
            raise HTTPException(status_code=500, detail="Failed to identify movie.")
        return result
    except HTTPException:
        raise
    except Exception as exc:
        raise HTTPException(status_code=500, detail=f"Movie search failed: {exc}") from exc
