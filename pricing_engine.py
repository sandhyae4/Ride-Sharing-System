from datetime import datetime

class PricingEngine:
    def __init__(self):
        self.base_fare = 2.5
        self.per_km_rate = 1.5
        self.per_minute_rate = 0.3
        self.minimum_fare = 5.0
        self.surge_multiplier = 1.0
    
    def calculate_price(self, distance: float, estimated_time: float, surge: float = 1.0) -> float:
        """Calculate trip price with dynamic pricing"""
        base_price = self.base_fare + (distance * self.per_km_rate) + (estimated_time * self.per_minute_rate)
        final_price = max(base_price * surge, self.minimum_fare)
        return round(final_price, 2)
    
    def calculate_surge_pricing(self, demand: int, supply: int, time_of_day: datetime) -> float:
        """Calculate surge multiplier based on demand/supply ratio and time"""
        if supply == 0:
            return 2.5
        
        demand_supply_ratio = demand / supply
        surge = 1.0
        
        # Demand-based surge
        if demand_supply_ratio > 3:
            surge = 2.5
        elif demand_supply_ratio > 2:
            surge = 2.0
        elif demand_supply_ratio > 1.5:
            surge = 1.5
        
        # Peak hours surge (7-9 AM, 5-8 PM)
        hour = time_of_day.hour
        if (7 <= hour <= 9) or (17 <= hour <= 20):
            surge *= 1.3
        
        return round(surge, 2)
    
    def get_price_breakdown(self, distance: float, estimated_time: float, surge: float = 1.0) -> dict:
        """Get detailed price breakdown"""
        base = self.base_fare
        distance_cost = distance * self.per_km_rate
        time_cost = estimated_time * self.per_minute_rate
        subtotal = base + distance_cost + time_cost
        surge_amount = subtotal * (surge - 1)
        total = max(subtotal * surge, self.minimum_fare)
        
        return {
            "base_fare": round(base, 2),
            "distance_cost": round(distance_cost, 2),
            "time_cost": round(time_cost, 2),
            "subtotal": round(subtotal, 2),
            "surge_multiplier": surge,
            "surge_amount": round(surge_amount, 2),
            "total": round(total, 2)
        }
