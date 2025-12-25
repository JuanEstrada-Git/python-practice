class Vehicle:
    type = "Vehicle"

    def __init__(self, wheels, max_speed):
        if wheels < 1:
            raise Exception("Is not a vehicle.")
        self.wheels = wheels
        self.max_speed = max_speed
    
    def identify(self):
        if self.wheels == 2:
            self.type = "Motorcycle"
        elif self.wheels = 4:
            self.type = "Car"
        else:
            self.type = "Vehicle" 
    
    @staticmethod
    def can_drive(vehicle):
        return vehicle.max_speed > 0
    
    @classmethod
    def factory(cls,data):
        return[cls(w,s) for w,s in data]

    