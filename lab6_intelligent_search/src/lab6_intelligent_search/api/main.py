from fastapi import FastAPI
from pydantic import BaseModel
from lab6_intelligent_search.services.search_service import find_route

app = FastAPI(title="Laboratorio 6 - Sistemas Inteligentes")

class RouteRequest(BaseModel):
    start: str
    goal: str

@app.post('/find-route')
def search_route(request: RouteRequest):
    return find_route(request.start, request.goal)