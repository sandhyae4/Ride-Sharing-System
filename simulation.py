import random
import time
from models import Location
from ride_sharing_system import RideSharingSystem

class RideSimulation:
    def __init__(self):
        self.system = RideSharingSystem()
        self.city_bounds = {
            "lat_min": 40.7000, "lat_max": 40.8000,
            "lon_min": -74.0200, "lon_max": -73.9000
        }
    
    def random_location(self) -> Location:
        """Generate random location within city bounds"""
        lat = random.uniform(self.city_bounds["lat_min"], self.city_bounds["lat_max"])
        lon = random.uniform(self.city_bounds["lon_min"], self.city_bounds["lon_max"])
        return Location(lat, lon)
    
    def setup_simulation(self, num_drivers: int = 10, num_riders: int = 5):
        """Setup simulation with drivers and riders"""
        print("🚗 Setting up Ride Sharing Simulation...")
        print(f"Registering {num_drivers} drivers and {num_riders} riders\n")
        
        # Register drivers
        for i in range(num_drivers):
            location = self.random_location()
            driver = self.system.register_driver(
                f"Driver_{i+1}",
                f"+1-555-{1000+i}",
                location
            )
            print(f"✓ {driver.name} registered at ({location.latitude:.4f}, {location.longitude:.4f})")
        
        print()
        
        # Register riders
        for i in range(num_riders):
            location = self.random_location()
            rider = self.system.register_rider(
                f"Rider_{i+1}",
                f"+1-555-{2000+i}",
                location
            )
            print(f"✓ {rider.name} registered at ({location.latitude:.4f}, {location.longitude:.4f})")
        
        print("\n" + "="*60 + "\n")
    
    def simulate_trips(self, num_trips: int = 5):
        """Simulate multiple trips"""
        print(f"🎯 Simulating {num_trips} trips...\n")
        
        for i in range(num_trips):
            if not self.system.riders:
                break
            
            rider = random.choice(self.system.riders)
            pickup = self.random_location()
            dropoff = self.random_location()
            
            print(f"Trip #{i+1}: {rider.name} requesting ride")
            print(f"  Pickup: ({pickup.latitude:.4f}, {pickup.longitude:.4f})")
            print(f"  Dropoff: ({dropoff.latitude:.4f}, {dropoff.longitude:.4f})")
            
            trip = self.system.request_ride(rider, pickup, dropoff)
            
            if trip:
                print(f"  ✓ Matched with {trip.driver.name}")
                print(f"  Distance: {trip.distance:.2f} km")
                print(f"  ETA: {trip.estimated_time:.1f} minutes")
                print(f"  Price: ${trip.price:.2f}")
                
                # Simulate trip progress
                time.sleep(0.5)
                self.system.trip_manager.start_trip(trip.id)
                print(f"  🚗 Trip started")
                
                time.sleep(0.5)
                self.system.trip_manager.complete_trip(trip.id)
                print(f"  ✓ Trip completed\n")
            else:
                print(f"  ✗ No available drivers nearby\n")
            
            time.sleep(0.3)
        
        print("="*60 + "\n")
    
    def display_stats(self):
        """Display system statistics"""
        stats = self.system.get_system_stats()
        print("📊 System Statistics:")
        print(f"  Total Drivers: {stats['total_drivers']}")
        print(f"  Available Drivers: {stats['available_drivers']}")
        print(f"  Total Riders: {stats['total_riders']}")
        print(f"  Active Trips: {stats['active_trips']}")
        print(f"  Completed Trips: {stats['completed_trips']}")
        print("\n" + "="*60)

def run_simulation():
    """Run the complete simulation"""
    sim = RideSimulation()
    sim.setup_simulation(num_drivers=10, num_riders=5)
    sim.simulate_trips(num_trips=8)
    sim.display_stats()

if __name__ == "__main__":
    run_simulation()
