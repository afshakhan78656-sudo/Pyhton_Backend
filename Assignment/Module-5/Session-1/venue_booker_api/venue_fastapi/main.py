from fastapi import FastAPI

app = FastAPI(
    title="VenueNest India API",
    description="Local FastAPI service for VenueNest India city venue counts.",
    version="1.0.0",
)

cities = [
    {"name": "Ahmedabad", "state": "Gujarat", "venue_count": 18},
    {"name": "Mumbai", "state": "Maharashtra", "venue_count": 32},
    {"name": "Jaipur", "state": "Rajasthan", "venue_count": 12},
    {"name": "New Delhi", "state": "Delhi", "venue_count": 25},
    {"name": "Bengaluru", "state": "Karnataka", "venue_count": 21},
    {"name": "Varanasi", "state": "Uttar Pradesh", "venue_count": 8},
]


@app.get("/cities")
def get_cities():
    return cities
