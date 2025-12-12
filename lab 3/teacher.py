class Teacher:
    def __init__(self, name):
        self.name = name
        print(f"Teacher was created: {name}")

class Lecturer(Teacher):
    def can_teach_lecture(self):
        return True
    
    def can_teach_practical(self):
        return True

class Assistant(Teacher):
    def can_teach_lecture(self):
        return False
    
    def can_teach_practical(self):
        return True

class ExternalMentor(Teacher):
    def can_teach_lecture(self):
        return False
    
    def can_teach_practical(self):
        return False