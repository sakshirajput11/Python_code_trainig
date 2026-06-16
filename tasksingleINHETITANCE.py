class Person:
    def walk(self):
        print("Person is walking")

    def talk(self):
        print("Person is talking")


class Student(Person):
    def study(self):
        print("Student is studying")

    def attend_class(self):
        print("Student is attending class")


obj = Student()

obj.walk()
obj.talk()
obj.study()
obj.attend_class()