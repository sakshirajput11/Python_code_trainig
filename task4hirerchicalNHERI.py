class Vehicle:
    def start(self):
        print("Vehicle started")

    def stop(self):
        print("Vehicle stopped")


class Bus(Vehicle):
    def route(self):
        print("Bus is on route 101")


class Bike(Vehicle):
    def wheelie(self):
        print("Bike is doing a wheelie")


class Car(Vehicle):
    def music(self):
        print("Car music system is on")


bus = Bus()
bike = Bike()
car = Car()

bus.start()
bus.route()
bus.stop()

bike.start()
bike.wheelie()
bike.stop()

car.start()
car.music()
car.stop()