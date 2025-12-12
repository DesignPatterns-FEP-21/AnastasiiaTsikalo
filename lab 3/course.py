class Course:
    def __init__(self, name, course_type, session_factory):
        self.name = name
        self.course_type = course_type
        self.session_factory = session_factory
        self.lectures = []
        self.practicals = []
        self.coursework = None
        print(f"Course: {name} was created")

    def add_lecture(self, time, room, teacher):
        lecture = self.session_factory.create_session("lecture", time, room, teacher)
        self.lectures.append(lecture)
        return lecture

    def add_practical(self, time, room, teacher):
        practical = self.session_factory.create_session("practical", time, room, teacher)
        self.practicals.append(practical)
        return practical

    def set_coursework(self, title, supervisor):
        if hasattr(self.course_type, 'coursework_type'):
            self.coursework = self.course_type.coursework_type(title, supervisor)
        return self.coursework

    def show_schedule(self):
        print(f"\nSchedule for {self.name}:")
        for lecture in self.lectures:
            print(f"  - {lecture.get_details()}")
        for practical in self.practicals:
            print(f"  - {practical.get_details()}")