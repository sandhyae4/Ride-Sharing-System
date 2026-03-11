from typing import List, Optional
from datetime import datetime
from models import Trip, Rider, Driver, Location
from distance_calculator import DistanceCalculator
from driver_matcher import DriverMatcher
from pricing_engine import PricingEngine

class TripManager:
    def __init__(self):
        self.trips: List[Trip] = []
        self.distance_calc = DistanceCalculator()
        self.driver_matcher = DriverMatcher()
        self.pricing_engine = PricingEngine()
    
    def request_trip(self, rider: Rider, pickup: Location, dropoff: Location, available_drivers: List[Driver], surge: float = 1.0) -> Optional[Trip]:
        """Request a new trip"""
        driver = self.driver_matcher.find_nearest_driver(pickup, available_drivers)
        
        if not driver:
            return None
        
        distance = self.distance_calc.haversine_distance(pickup, dropoff)
        eta = self.distance_calc.calculate_eta(distance)
        price = self.pricing_engine.calculate_price(distance, eta, surge)
        
        trip = Trip(rider, driver, pickup, dropoff, distance, eta, price)
        self.trips.append(trip)
        driver.is_available = False
        
        return trip
    
    def start_trip(self, trip_id: str) -> bool:
        """Start a trip"""
        trip = self._find_trip(trip_id)
        if trip and trip.status == "requested":
            trip.status = "in_progress"
            trip.start_time = datetime.now()
            return True
        return False
    
    def complete_trip(self, trip_id: str) -> bool:
        """Complete a trip"""
        trip = self._find_trip(trip_id)
        if trip and trip.status == "in_progress":
            trip.status = "completed"
            trip.end_time = datetime.now()
            trip.driver.is_available = True
            trip.driver.total_trips += 1
            return True
        return False
    
    def cancel_trip(self, trip_id: str) -> bool:
        """Cancel a trip"""
        trip = self._find_trip(trip_id)
        if trip and trip.status in ["requested", "in_progress"]:
            trip.status = "cancelled"
            trip.driver.is_available = True
            return True
        return False
    
    def _find_trip(self, trip_id: str) -> Optional[Trip]:
        """Find trip by ID"""
        for trip in self.trips:
            if trip.id == trip_id:
                return trip
        return None
    
    def get_active_trips(self) -> List[Trip]:
        """Get all active trips"""
        return [t for t in self.trips if t.status in ["requested", "in_progress"]]
    
    def get_completed_trips(self) -> List[Trip]:
        """Get all completed trips"""
        return [t for t in self.trips if t.status == "completed"]
