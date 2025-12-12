class StudentGroup:
    def __init__(self, name):
        self.name = name
        self.students = []
        self.sessions = []
        self.courseworks = []
        print(f"Group was created: {name}")

    def add_student(self, student):
        self.students.append(student)
        student.assign_to_group(self)

    def add_session(self, session):
        for existing in self.sessions:
            if existing.time == session.time:
                print(f"Warning! {session.time} has already chosen")
                return False
        
        self.sessions.append(session)
        print(f"Lesson was added: {session.time}")
        return True

    def enroll_in_course(self, course):
        print(f"\nGroup {self.name} was registrated to course: {course.name}")
        
        for lecture in course.lectures:
            if not self.add_session(lecture):
                print("Unable to record due to the time conflict")
                return False
        
        for practical in course.practicals:
            if not self.add_session(practical):
                print("Unable to record due to the schedule conflict")
                return False
        
        if course.coursework:
            self.courseworks.append(course.coursework)
        
        for student in self.students:
            student.enroll_in_course(course)
        
        print(f"Group: {self.name} has been added to course {course.name} successfully")
        return True

    def show_schedule(self):
        print(f"\nGroup's schedule {self.name}:")
        for session in self.sessions:
            print(f"  - {session.get_details()}")

    def submit_courseworks(self):
        print(f"\nCourse work are passed {self.name}:")
        for coursework in self.courseworks:
            coursework.submit(f"Course work from group {self.name}")