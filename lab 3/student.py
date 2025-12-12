class Student:
    def __init__(self, first_name, last_name):
        self.first_name = first_name
        self.last_name = last_name
        self.group = None
        self.courses = []
        print(f"Student was created: {first_name} {last_name}")

    def assign_to_group(self, group):
        self.group = group
        print(f"{self.first_name} was added to group {group.name}")

    def enroll_in_course(self, course):
        self.courses.append(course)
        print(f"{self.first_name} was added to course {course.name}")

    def __str__(self):
        return f"{self.first_name} {self.last_name}"