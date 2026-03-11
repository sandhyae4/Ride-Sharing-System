from dataclasses import dataclass
from typing import Optional
from datetime import datetime
import uuid

@dataclass
class Location:
    latitude: float
    longitude: float

@dataclass
class Driver:
    id: str
    name: str
    phone: str
    location: Location
    is_available: bool = True
    rating: float = 5.0
    total_trips: int = 0
    
    def __init__(self, name: str, phone: str, location: Location):
        self.id = str(uuid.uuid4())
        self.name = name
        self.phone = phone
        self.location = location
        self.is_available = True
        self.rating = 5.0
        self.total_trips = 0

@dataclass
class Rider:
    id: str
    name: str
    phone: str
    location: Location
    rating: float = 5.0
    
    def __init__(self, name: str, phone: str, location: Location):
        self.id = str(uuid.uuid4())
        self.name = name
        self.phone = phone
        self.location = location
        self.rating = 5.0

@dataclass
class Trip:
    id: str
    rider: Rider
    driver: Driver
    pickup_location: Location
    dropoff_location: Location
    distance: float
    estimated_time: float
    price: float
    status: str = "requested"
    start_time: Optional[datetime] = None
    end_time: Optional[datetime] = None
    
    def __init__(self, rider: Rider, driver: Driver, pickup: Location, dropoff: Location, distance: float, eta: float, price: float):
        self.id = str(uuid.uuid4())
        self.rider = rider
        self.driver = driver
        self.pickup_location = pickup
        self.dropoff_location = dropoff
        self.distance = distance
        self.estimated_time = eta
        self.price = price
        self.status = "requested"
