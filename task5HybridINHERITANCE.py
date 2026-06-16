class Animal:
    def breathe(self):
        print("Animal is breathing")


class Dog(Animal):
    def bark(self):
        print("Dog is barking")


class Cat(Animal):
    def meow(self):
        print("Cat is meowing")


class Pet(Dog, Cat):
    def play(self):
        print("Pet is playing")


obj = Pet()

obj.breathe()
obj.bark()
obj.meow()
obj.play()