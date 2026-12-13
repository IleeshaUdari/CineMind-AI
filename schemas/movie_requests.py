from pydantic import BaseModel,Field

class MovieAnalysisRequest(BaseModel):
    movie : str = Field(...,min_length=1,description="Movie Title to analysis")

class MovieFindRequest(BaseModel):
    description : str = Field(...,min_length=10,description="Description of the movie you remember")

