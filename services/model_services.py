import os

from dotenv import load_dotenv
from langchain_core.prompts import ChatPromptTemplate
from langchain_ollama import ChatOllama

from models.movie_model import MovieAnalysis
from schemas.movie_responses import MovieAnalysisResponses, MovieFindResponse

load_dotenv()

MODEL_NAME = os.getenv("OLLAMA_MODEL", "llama3.2:latest")

llm = ChatOllama(model=MODEL_NAME, temperature=0.3)

def analyze_movie(movie:str) -> MovieAnalysisResponses | None:
    prompt = ChatPromptTemplate.from_messages([
        ("system" ,"""
        You are an expert film analyst and film studies assistant.
        The User will provide yhe name io a movie.
        Analyze the mobie in useful and  educational way.
        Your Analysis must include:
        1. Movie Title
        2.Release year
        3.Director
        4.Generes
        5.A short overview
        6.Important Themes
        7.Interesting topic
        8.Similar Movie
        9.Context Movies
        10.Deeper Questions
        
        IMPORTANT:
        DO NOT RECOMMENDED MOVIES ONLY BECAUSE THEY ARE POPULAR.
        
        for CONTEXT MOVIES, recommended older or related films that 
        colud help the user understand the ideas, filmaking style, genre , themes,
        or influences behind the requested movie.
        
        for every context movie explain:
        -WHY THE USER SHOULD WATCH IT
        -HOW IT CONNECTS TO THE REQUESTED MOVIE
        
        for INTERESTIONG TOPICS,identify things that films student would interesting to investigate.
        
        Try to identify subtle or easily missed aspects of the movie.
        
        for DEEPER QUESTIONS, create questions that encourage critical thinking rather than factual answers.
        
        Return the results using the reqquested structured format.
        
        """),

        ("human", "Analyze this movie:\n\n{movie}")
    ])

    structured_llm = llm.with_structured_output(MovieAnalysis)

    chain = prompt | structured_llm

    result = chain.invoke({"movie" : movie})

    return result


def find_movie(description: str) -> MovieFindResponse | None:
    prompt = ChatPromptTemplate.from_messages([
    ("system", """
    You are an expert movie identification assistant.
    The user does not remember the name of movie.
    Use the description to identify the most likely movie.
    
    Return:
    -Most likely movie title
    -Release year
    -Confidence Level
    -Explanation of why it matches
    -Minimum Three similar movies
    
    Do not pretend to be certain when the description is ambigous.
    
    If there are multiple plausible movies,choose the strongest candidate
    and explain the uncertainty."""),

    ("human", "I remember a movie with this description:\n\n{description}")
])

    structured_llm = llm.with_structured_output(MovieFindResponse)

    chain = prompt | structured_llm

    result = chain.invoke({"description" : description})

    return result
