from pydantic import BaseModel, Field

class Event(BaseModel):
    team: str = Field(..., example="Team A")
    sport: str = Field(..., example="Basketball")
    score: int = Field(..., example=95)
