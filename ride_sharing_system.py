from typing import List
from datetime import datetime
from models import Driver, Rider, Location
from trip_manager import TripManager
from pricing_engine import PricingEngine

class RideSharingSystem:
    def __init__(self):
        self.drivers: List[Driver] = []
        self.riders: List[Rider] = []
        self.trip_manager = TripManager()
        self.pricing_engine = PricingEngine()
    
    def register_driver(self, name: str, phone: str, location: Location) -> Driver:
        """Register a new driver"""
        driver = Driver(name, phone, location)
        self.drivers.append(driver)
        return driver
    
    def register_rider(self, name: str, phone: str, location: Location) -> Rider:
        """Register a new rider"""
        rider = Rider(name, phone, location)
        self.riders.append(rider)
        return rider
    
    def request_ride(self, rider: Rider, pickup: Location, dropoff: Location):
        """Request a ride with dynamic pricing"""
        active_trips = len(self.trip_manager.get_active_trips())
        available_drivers_count = sum(1 for d in self.drivers if d.is_available)
        
        surge = self.pricing_engine.calculate_surge_pricing(
            active_trips + 1, 
            available_drivers_count, 
            datetime.now()
        )
        
        trip = self.trip_manager.request_trip(rider, pickup, dropoff, self.drivers, surge)
        return trip
    
    def update_driver_location(self, driver_id: str, new_location: Location):
        """Update driver's current location"""
        for driver in self.drivers:
            if driver.id == driver_id:
                driver.location = new_location
                return True
        return False
    
    def get_available_drivers(self) -> List[Driver]:
        """Get all available drivers"""
        return [d for d in self.drivers if d.is_available]
    
    def get_system_stats(self) -> dict:
        """Get system statistics"""
        return {
            "total_drivers": len(self.drivers),
            "available_drivers": len(self.get_available_drivers()),
            "total_riders": len(self.riders),
            "active_trips": len(self.trip_manager.get_active_trips()),
            "completed_trips": len(self.trip_manager.get_completed_trips())
        }
