import math
from models import Location

class DistanceCalculator:
    @staticmethod
    def haversine_distance(loc1: Location, loc2: Location) -> float:
        """Calculate distance between two locations using Haversine formula (in km)"""
        R = 6371  # Earth's radius in kilometers
        
        lat1, lon1 = math.radians(loc1.latitude), math.radians(loc1.longitude)
        lat2, lon2 = math.radians(loc2.latitude), math.radians(loc2.longitude)
        
        dlat = lat2 - lat1
        dlon = lon2 - lon1
        
        a = math.sin(dlat/2)**2 + math.cos(lat1) * math.cos(lat2) * math.sin(dlon/2)**2
        c = 2 * math.asin(math.sqrt(a))
        
        return R * c
    
    @staticmethod
    def calculate_eta(distance: float, avg_speed: float = 40) -> float:
        """Calculate estimated time of arrival in minutes"""
        return (distance / avg_speed) * 60
