import time
import random
from IPython.display import clear_output

class TrafficSignal:
    def __init__(self, intersection_name):
        self.name = intersection_name
        self.state = "RED"  # Initial state
        self.timers = {"GREEN": 10, "YELLOW": 3, "RED": 13}

    def change_state(self, new_state):
        """Updates the traffic signal state."""
        self.state = new_state

    def display_signal(self, vehicle_count):
        """Renders the signal state visually in Google Colab."""
        clear_output(wait=True)
        print("=" * 40)
        print(f" TRAFFIC SYSTEM: {self.name.upper()} ")
        print("=" * 40)
        
        # Visual ASCII indicators
        g_light = "[G]" if self.state == "GREEN" else "[ ]"
        y_light = "[Y]" if self.state == "YELLOW" else "[ ]"
        r_light = "[R]" if self.state == "RED" else "[ ]"
        
        print(f"Signal Status: {r_light} {y_light} {g_light}")
        print(f"Current State: {self.state}")
        print(f"Vehicles Queued: {vehicle_count}")
        print("-" * 40)

def run_simulation(cycles=2):
    """Runs the traffic light cycle simulation."""
    signal = TrafficSignal("Main St & 5th Ave")
    
    for cycle in range(1, cycles + 1):
        print(f"Starting Cycle {cycle}...")
        time.sleep(1)
        
        # 1. GREEN PHASE
        signal.change_state("GREEN")
        for remaining in range(signal.timers["GREEN"], 0, -1):
            vehicles = random.randint(1, 5)  # Simulating moving traffic
            signal.display_signal(vehicles)
            print(f"Action: GO! Traffic flowing smoothly.")
            print(f"Time remaining: {remaining}s")
            time.sleep(1)
            
        # 2. YELLOW PHASE
        signal.change_state("YELLOW")
        for remaining in range(signal.timers["YELLOW"], 0, -1):
            vehicles = random.randint(1, 3)
            signal.display_signal(vehicles)
            print(f"Action: CLEAR INTERSECTION! Prepare to stop.")
            print(f"Time remaining: {remaining}s")
            time.sleep(1)
            
        # 3. RED PHASE
        signal.change_state("RED")
        for remaining in range(signal.timers["RED"], 0, -1):
            vehicles = random.randint(5, 15)  # Traffic builds up
            signal.display_signal(vehicles)
            print(f"Action: STOP! Cross-traffic has the right of way.")
            print(f"Time remaining: {remaining}s")
            time.sleep(1)

    clear_output()
    print("Simulation completed successfully!")

# Execute the simulation in Google Colab
if __name__ == "__main__":
    run_simulation(cycles=2)
