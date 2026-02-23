from models import TripPlan, TripDetail
from typing import List
import random

def generate_trip_plan(destination: str, duration_days: int) -> TripPlan:
    """
    Simulates an AI agent generating a trip plan.
    In a real scenario, this would involve NLP, external APIs, etc.
    """
    destination_lower = destination.lower()
    total_amount = 0.0
    places: List[TripDetail] = []
    notes = f"This is a sample plan for your {duration_days}-day trip to {destination}. " \
            "Actual prices and availability may vary. Please confirm details before booking."

    base_cost_per_day = 200.0 # Base cost for a generic trip

    if "paris" in destination_lower:
        total_amount = 300.0 * duration_days + random.uniform(500, 1000) # Scale amount by duration and add variability
        places = [
            TripDetail(place="Eiffel Tower", description="Iconic iron lattice tower on the Champ de Mars."),
            TripDetail(place="Louvre Museum", description="Home to thousands of works of art, including the Mona Lisa."),
            TripDetail(place="Notre Dame Cathedral", description="Historic Catholic cathedral, currently undergoing restoration."),
            TripDetail(place="Seine River Cruise", description="Enjoy the city's landmarks from the water.")
        ]
        notes += "Paris is known for its romantic atmosphere, art, and delicious cuisine."
    elif "tokyo" in destination_lower:
        total_amount = 350.0 * duration_days + random.uniform(700, 1200)
        places = [
            TripDetail(place="Shibuya Crossing", description="World's busiest intersection."),
            TripDetail(place="Senso-ji Temple", description="Tokyo's oldest temple."),
            TripDetail(place="Imperial Palace", description="Primary residence of the Emperor of Japan."),
            TripDetail(place="Mount Fuji Day Trip", description="Iconic active volcano and Japan's tallest peak.")
        ]
        notes += "Tokyo offers a unique blend of traditional culture and futuristic innovation."
    elif "new york" in destination_lower or "nyc" in destination_lower:
        total_amount = 320.0 * duration_days + random.uniform(600, 1100)
        places = [
            TripDetail(place="Statue of Liberty", description="Iconic symbol of freedom and democracy."),
            TripDetail(place="Times Square", description="Bustling commercial hub and entertainment center."),
            TripDetail(place="Central Park", description="Vast urban park in Manhattan."),
            TripDetail(place="Broadway Show", description="Experience world-class theatre.")
        ]
        notes += "New York City is a vibrant metropolis with endless attractions and cultural experiences."
    else:
        # Generic plan for any other destination
        total_amount = base_cost_per_day * duration_days + random.uniform(300, 800)
        places = [
            TripDetail(place="City Center/Downtown", description="Explore the main commercial and cultural hub."),
            TripDetail(place="Local Landmark", description="Visit a famous local monument or attraction."),
            TripDetail(place="Nature Park/Garden", description="Enjoy some greenery and fresh air."),
            TripDetail(place="Local Market", description="Discover local products and cuisine.")
        ]
        notes += f"Here's a generic plan for {destination}. Research specific attractions based on your interests!"

    # Ensure total amount is always positive and reasonable
    if total_amount < 500:
        total_amount = 500.0 # Minimum trip cost
    
    # Limit places to visit based on duration for more realistic plan
    num_places = min(len(places), max(1, duration_days // 2))
    random.shuffle(places)

    return TripPlan(
        destination=destination,
        total_amount_usd=round(total_amount, 2),
        places_to_visit=places[:num_places],
        notes=notes
    )
