from teacher import Lecturer, Assistant, ExternalMentor
from sessions.session_factory import SessionFactory
from coursework_factory import CourseFactory
from course import Course
from student_group import StudentGroup
from student import Student

def main():
    print("Course management system\n")

    print("Teachers created")
    lecturer = Lecturer("Dr. Ivan Petrenko")
    assistant = Assistant("As. Oleksandr Ivanenko")
    mentor = ExternalMentor("Mentor Oksana Kovalenko")

    session_factory = SessionFactory()
    course_factory = CourseFactory()


    print("\nCourses were created:")
    programming_course_type = course_factory.create_course("programming")
    databases_course_type = course_factory.create_course("databases")
    
    programming_course = Course("Programming", programming_course_type, session_factory)
    databases_course = Course("Databases", databases_course_type, session_factory)

    programming_course.add_lecture("Monday 9:00", "Audience 101", lecturer)
    programming_course.add_practical("Wednesday 14:00", "Computer laboratory 1", assistant)
    programming_course.set_coursework("Web Application", mentor)

    databases_course.add_lecture("Tuesday 10:00", "Audience 102", lecturer)
    databases_course.add_practical("Thursday 16:00", "Computer laboratory 2", assistant)
    databases_course.set_coursework("Database Project", mentor)

    print("\nStudents and groups were created:")
    group1 = StudentGroup("FeP-21")
    group2 = StudentGroup("FeP-22")

    student1 = Student("Ivan", "Petrenko")
    student2 = Student("Mary", "Koval")
    student3 = Student("Oleh", "Sydorenko")

    student4 = Student("Anna", "Shevchenko")
    student5 = Student("Petro", "Bondarenko")

    group1.add_student(student1)
    group1.add_student(student2)
    group1.add_student(student3)

    group2.add_student(student4)
    group2.add_student(student5)

    print("\nRegister for courses:")
    group1.enroll_in_course(programming_course)
    group2.enroll_in_course(databases_course)

    print("\nSchedule:")
    group1.show_schedule()
    group2.show_schedule()

    print("\nTesting for schedule conflict:")
    conflict_lecture = session_factory.create_session("lecture", "Monday 9:00", "Audience 103", lecturer)
    group1.add_session(conflict_lecture)

    print("\nPassed course works:")
    group1.submit_courseworks()
    group2.submit_courseworks()

    print("\nInformation about students:")
    print(f"{student1}: group {student1.group.name}, courses: {len(student1.courses)}")
    print(f"{student4}: group {student4.group.name}, courses: {len(student4.courses)}")

    print("\nSystem works correctly!")

if __name__ == "__main__":
    main()