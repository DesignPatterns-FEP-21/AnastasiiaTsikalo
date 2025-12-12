from coursework import GitHubCourseWork, OnlineCourseWork

class CourseFactory:
    def create_course(self, course_type):
        if course_type == "programming":
            return ProgrammingCourse()
        elif course_type == "databases":
            return DatabaseCourse()
        elif course_type == "math":
            return MathCourse()
        else:
            raise ValueError("Unknown course type")

class ProgrammingCourse:
    def __init__(self):
        self.name = "Programming"
        self.coursework_type = GitHubCourseWork
        print("Programming course was created")

class DatabaseCourse:
    def __init__(self):
        self.name = "Databases"
        self.coursework_type = OnlineCourseWork
        print("Database course was created")

class MathCourse:
    def __init__(self):
        self.name = "Math"
        self.coursework_type = OnlineCourseWork
        print("Math course was created")