from pydantic import BaseModel

from models.movie_model import MovieAnalysis


class MovieAnalysisResponses(MovieAnalysis):
    pass

class MovieFindResponse(BaseModel):
    title : str
    year : str
    confidence : str
    reason : str
    similar_movies : list[str]