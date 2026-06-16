class Dog:
    def sound(self):
        print("Dog Says Woof !!")

class Cat:
    def sound(self):
        print("Dog Says Meow !!")
    
class Cow:
    def sound(self):
        print("Dog Says Moo !!")

#Same method name - sound()
#Different behaviour

d = Dog()
d.sound

c = Cat()
c.sound()

co = Cow()
co.sound()