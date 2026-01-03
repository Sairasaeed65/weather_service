from fastapi import FastAPI
from pydantic import BaseModel
from typing import List

app = FastAPI()

# Request model
class WeatherRequest(BaseModel):
    temperatures: List[float]

# Response model
class WeatherResponse(BaseModel):
    average: float
    minimum: float
    maximum: float

@app.post("/calculate", response_model=WeatherResponse)
def calculate_weather(data: WeatherRequest):
    temps = data.temperatures
    
    avg_temp = sum(temps) / len(temps)
    min_temp = min(temps)
    max_temp = max(temps)
    
    return WeatherResponse(
        average=avg_temp,
        minimum=min_temp,
        maximum=max_temp
    )
