# Electronic devices showing polymorphism
class Laptop:
    def turn_on(self):
        print("Laptop is booting up")

class Smartphone:
    def turn_on(self):
        print("Smartphone is starting")

class SmartTV:
    def turn_on(self):
        print("Smart TV is powering on")


# Create objects
laptop = Laptop()
phone = Smartphone()
tv = SmartTV()

# Polymorphism in action
devices = [laptop, phone, tv]

for device in devices:
    device.turn_on()

