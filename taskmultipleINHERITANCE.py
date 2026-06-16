class Teacher:
    def teach(self):
        print("Teacher is teaching")


class Principal:
    def manage_school(self):
        print("Principal is managing school")


class HeadTeacher(Teacher, Principal):
    def take_assembly(self):
        print("HeadTeacher is taking assembly")


obj = HeadTeacher()

obj.teach()
obj.manage_school()
obj.take_assembly()