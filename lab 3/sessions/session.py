class ClassSession:
    def __init__(self, time, room, teacher):
        self.time = time
        self.room = room
        self.teacher = teacher
        print(f"Session was created: {time} in {room}")

class LectureSession(ClassSession):
    def get_details(self):
        return f"Lecture: {self.time}, {self.room}, {self.teacher.name}"

class PracticalSession(ClassSession):
    def get_details(self):
        return f"Practical: {self.time}, {self.room}, {self.teacher.name}"