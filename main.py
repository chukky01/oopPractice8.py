# ---------- POLYMORPHISM DEMONSTRATION ----------
# Base class: Vehicle (generic blueprint)

class Vehicle:
    def __init__(self, brand, model, year):
        # common attributes every vehicle has
        self.brand = brand
        self.model = model
        self.year = year

    # ---- generic behaviour (will be overridden) ----
    def start(self):
        print("Vehicle is starting")

    def stop(self):
        print("Vehicle is stopping")


# ---------- DERIVED CLASSES ----------
# Each subclass *overrides* start/stop to provide specialised behaviour.

class Car(Vehicle):
    def __init__(self, brand, model, year, number_of_doors):
        super().__init__(brand, model, year)   # call parent constructor
        self.number_of_doors = number_of_doors  # car-specific attribute

    # ---- override parent behaviour ----
    def start(self):
        print("Car is starting")

    def stop(self):
        print("Car is stopping")


class Motorcycle(Vehicle):
    def __init__(self, brand, model, year):
        super().__init__(brand, model, year)   # call parent constructor

    # ---- override parent behaviour ----
    def start(self):
        print("Motorcycle is starting")

    def stop(self):
        print("Motorcycle is stopping")


# ---------- POLYMORPHIC USAGE ----------
# Build a heterogeneous list: each element is-a Vehicle but behaves differently.
vehicles = [
    Car("Ford", "Focus", 2008, 5),
    Motorcycle("Honda", "Scoopy", 2018)
]

# Iterate through the list and treat every element as a generic Vehicle.
# Python's dynamic dispatch automatically calls the correct overridden method.
for vehicle in vehicles:
    # Safety check: ensure the object really is a Vehicle (or subclass)
    if isinstance(vehicle, Vehicle):
        print(f"Inspecting {vehicle.brand} {vehicle.model} ({type(vehicle).__name__})")
        vehicle.start()   # polymorphic call – Car.start() or Motorcycle.start()
        vehicle.stop()    # polymorphic call – Car.stop() or Motorcycle.stop()
    else:
        raise Exception("Object is not a valid vehicle")

# ---------- ALTERNATIVE (COMMENTED-OUT) ----------
# Hard-coded type checking (less flexible than pure polymorphism above)
# for vehicle in vehicles:
#     if isinstance(vehicle, Car):
#         ...
#     elif isinstance(vehicle, Motorcycle):
#         ...
