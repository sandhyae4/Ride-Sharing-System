from typing import List, Optional
from models import Driver, Location
from distance_calculator import DistanceCalculator

class DriverMatcher:
    def __init__(self, max_search_radius: float = 5.0):
        self.max_search_radius = max_search_radius
        self.distance_calc = DistanceCalculator()
    
    def find_nearest_driver(self, rider_location: Location, available_drivers: List[Driver]) -> Optional[Driver]:
        """Find the nearest available driver within search radius"""
        nearest_driver = None
        min_distance = float('inf')
        
        for driver in available_drivers:
            if not driver.is_available:
                continue
            
            distance = self.distance_calc.haversine_distance(rider_location, driver.location)
            
            if distance <= self.max_search_radius and distance < min_distance:
                min_distance = distance
                nearest_driver = driver
        
        return nearest_driver
    
    def find_top_drivers(self, rider_location: Location, available_drivers: List[Driver], count: int = 3) -> List[tuple]:
        """Find top N nearest drivers with their distances"""
        driver_distances = []
        
        for driver in available_drivers:
            if driver.is_available:
                distance = self.distance_calc.haversine_distance(rider_location, driver.location)
                if distance <= self.max_search_radius:
                    driver_distances.append((driver, distance))
        
        driver_distances.sort(key=lambda x: x[1])
        return driver_distances[:count]
