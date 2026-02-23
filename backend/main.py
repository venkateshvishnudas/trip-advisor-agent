from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from models import TripRequest, TripPlan
from services import generate_trip_plan

app = FastAPI(
    title="Trip Advisor Agent API",
    description="API for planning personalized trips."
)

# CORS middleware to allow frontend to communicate
origins = [
    "http://localhost:3000",  # React default port
    "http://127.0.0.1:3000",
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
async def read_root():
    return {"message": "Welcome to the Trip Advisor Agent API!"}

@app.post("/plan-trip", response_model=TripPlan)
async def plan_trip_endpoint(request: TripRequest):
    """
    Takes user input for a trip and generates a detailed plan.
    """
    try:
        trip_plan = generate_trip_plan(request.destination, request.duration_days)
        return trip_plan
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
