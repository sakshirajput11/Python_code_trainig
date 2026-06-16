from abc import ABC, abstractmethod

#Principal = ABC
#Rules = abstractmethod
class Principle(ABC):

    @abstractmethod
    def wear_uniform(self): #Rule 1
        pass

    @abstractmethod
    def do_homework(self):
        pass

class Student(Principle):
    def wear_uniform(self):
        print("Wearing uniform")

    def do_homework(self):
        print("Homework done")

s = Student()
s.wear_uniform()
s.do_homework()
