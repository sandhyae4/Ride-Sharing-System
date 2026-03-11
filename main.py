from models import Location
from ride_sharing_system import RideSharingSystem
from simulation import run_simulation

import utils.transport
import utils.session
def demo_basic_usage():
    """Demonstrate basic system usage"""
    print("="*60)
    print("RIDE SHARING SYSTEM - BASIC DEMO")
    print("="*60 + "\n")
    
    system = RideSharingSystem()
    
    # Register drivers
    print("1. Registering Drivers...")
    d1 = system.register_driver("John Doe", "+1-555-0001", Location(40.7580, -73.9855))
    d2 = system.register_driver("Jane Smith", "+1-555-0002", Location(40.7614, -73.9776))
    d3 = system.register_driver("Mike Johnson", "+1-555-0003", Location(40.7489, -73.9680))
    print(f"   ✓ {d1.name}, {d2.name}, {d3.name} registered\n")
    
    # Register riders
    print("2. Registering Riders...")
    r1 = system.register_rider("Alice Brown", "+1-555-1001", Location(40.7589, -73.9851))
    print(f"   ✓ {r1.name} registered\n")
    
    # Request a ride
    print("3. Requesting a Ride...")
    pickup = Location(40.7589, -73.9851)
    dropoff = Location(40.7614, -73.9776)
    
    trip = system.request_ride(r1, pickup, dropoff)
    
    if trip:
        print(f"   ✓ Trip Created!")
        print(f"   Rider: {trip.rider.name}")
        print(f"   Driver: {trip.driver.name}")
        print(f"   Distance: {trip.distance:.2f} km")
        print(f"   ETA: {trip.estimated_time:.1f} minutes")
        print(f"   Price: ${trip.price:.2f}")
        print(f"   Status: {trip.status}\n")
        
        # Start trip
        print("4. Starting Trip...")
        system.trip_manager.start_trip(trip.id)
        print(f"   ✓ Trip status: {trip.status}\n")
        
        # Complete trip
        print("5. Completing Trip...")
        system.trip_manager.complete_trip(trip.id)
        print(f"   ✓ Trip status: {trip.status}\n")
    
    # Display stats
    print("6. System Statistics:")
    stats = system.get_system_stats()
    for key, value in stats.items():
        print(f"   {key.replace('_', ' ').title()}: {value}")
    
    print("\n" + "="*60 + "\n")

def main():
    """Main entry point"""
    print("\n🚗 UBER-LIKE RIDE SHARING SYSTEM 🚗\n")
    
    while True:
        print("Choose an option:")
        print("1. Run Basic Demo")
        print("2. Run Full Simulation")
        print("3. Exit")
        
        choice = input("\nEnter your choice (1-3): ").strip()
        
        if choice == "1":
            print()
            demo_basic_usage()
        elif choice == "2":
            print()
            run_simulation()
            print()
        elif choice == "3":
            print("\n👋 Thank you for using Ride Sharing System!\n")
            break
        else:
            print("\n❌ Invalid choice. Please try again.\n")

if __name__ == "__main__":
    main()
