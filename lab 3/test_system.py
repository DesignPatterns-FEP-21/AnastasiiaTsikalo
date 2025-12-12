import unittest
from teacher import Lecturer, Assistant, ExternalMentor
from sessions.session_factory import SessionFactory
from coursework_factory import CourseFactory
from course import Course
from student_group import StudentGroup
from student import Student
from coursework import OnlineCourseWork, GitHubCourseWork
from sessions.session import LectureSession, PracticalSession

class TestTeachers(unittest.TestCase):
    """Tests for teacher classes"""
    
    def test_lecturer_permissions(self):
        """Test lecturer permissions"""
        lecturer = Lecturer("Dr. Test")
        self.assertTrue(lecturer.can_teach_lecture())
        self.assertTrue(lecturer.can_teach_practical())
    
    def test_assistant_permissions(self):
        """Test assistant permissions"""
        assistant = Assistant("As. Test")
        self.assertFalse(assistant.can_teach_lecture())
        self.assertTrue(assistant.can_teach_practical())
    
    def test_mentor_permissions(self):
        """Test mentor permissions"""
        mentor = ExternalMentor("Mentor Test")
        self.assertFalse(mentor.can_teach_lecture())
        self.assertFalse(mentor.can_teach_practical())

class TestSessionFactory(unittest.TestCase):
    """Tests for session factory"""
    
    def setUp(self):
        self.factory = SessionFactory()
        self.teacher = Lecturer("Dr. Test")
    
    def test_create_lecture(self):
        """Test lecture creation"""
        lecture = self.factory.create_session("lecture", "Monday 10:00", "Room 101", self.teacher)
        self.assertIsInstance(lecture, LectureSession)
        self.assertEqual(lecture.time, "Monday 10:00")
        self.assertEqual(lecture.room, "Room 101")
    
    def test_create_practical(self):
        """Test practical creation"""
        practical = self.factory.create_session("practical", "Tuesday 14:00", "Lab 1", self.teacher)
        self.assertIsInstance(practical, PracticalSession)
        self.assertEqual(practical.time, "Tuesday 14:00")
    
    def test_invalid_session_type(self):
        """Test invalid session type"""
        with self.assertRaises(ValueError):
            self.factory.create_session("invalid", "Monday 10:00", "Room 101", self.teacher)

class TestCourseworkFactory(unittest.TestCase):
    """Tests for course factory"""
    
    def setUp(self):
        self.factory = CourseFactory()
    
    def test_create_programming_course(self):
        """Test programming course creation"""
        course = self.factory.create_course("programming")
        self.assertEqual(course.name, "Programming")
        self.assertEqual(course.coursework_type, GitHubCourseWork)
    
    def test_create_database_course(self):
        """Test database course creation"""
        course = self.factory.create_course("databases")
        self.assertEqual(course.name, "Databases")
        self.assertEqual(course.coursework_type, OnlineCourseWork)
    
    def test_create_math_course(self):
        """Test math course creation"""
        course = self.factory.create_course("math")
        self.assertEqual(course.name, "Math")
        self.assertEqual(course.coursework_type, OnlineCourseWork)
    
    def test_invalid_course_type(self):
        """Test invalid course type"""
        with self.assertRaises(ValueError):
            self.factory.create_course("invalid")

class TestCourse(unittest.TestCase):
    """Tests for Course class"""
    
    def setUp(self):
        self.session_factory = SessionFactory()
        course_factory = CourseFactory()
        self.course_type = course_factory.create_course("programming")
        self.teacher = Lecturer("Dr. Test")
        self.mentor = ExternalMentor("Mentor Test")
    
    def test_course_creation(self):
        """Test course creation"""
        course = Course("Test Course", self.course_type, self.session_factory)
        self.assertEqual(course.name, "Test Course")
        self.assertEqual(len(course.lectures), 0)
        self.assertEqual(len(course.practicals), 0)
        self.assertIsNone(course.coursework)
    
    def test_add_lecture(self):
        """Test adding lecture"""
        course = Course("Test Course", self.course_type, self.session_factory)
        course.add_lecture("Monday 9:00", "Audience 101", self.teacher)
        self.assertEqual(len(course.lectures), 1)
        self.assertIsInstance(course.lectures[0], LectureSession)
    
    def test_add_practical(self):
        """Test adding practical"""
        course = Course("Test Course", self.course_type, self.session_factory)
        course.add_practical("Wednesday 14:00", "Lab 1", self.teacher)
        self.assertEqual(len(course.practicals), 1)
        self.assertIsInstance(course.practicals[0], PracticalSession)
    
    def test_set_coursework(self):
        """Test setting coursework"""
        course = Course("Test Course", self.course_type, self.session_factory)
        coursework = course.set_coursework("Test Project", self.mentor)
        self.assertIsNotNone(coursework)
        self.assertIsInstance(coursework, GitHubCourseWork)
        self.assertEqual(coursework.title, "Test Project")

class TestStudent(unittest.TestCase):
    """Tests for Student class"""
    
    def setUp(self):
        self.student = Student("John", "Doe")
        self.group = StudentGroup("Test Group")
        self.course = Course("Test Course", None, None)
    
    def test_student_creation(self):
        """Test student creation"""
        self.assertEqual(self.student.first_name, "John")
        self.assertEqual(self.student.last_name, "Doe")
        self.assertIsNone(self.student.group)
        self.assertEqual(len(self.student.courses), 0)
    
    def test_assign_to_group(self):
        """Test assigning student to group"""
        self.student.assign_to_group(self.group)
        self.assertEqual(self.student.group, self.group)
    
    def test_enroll_in_course(self):
        """Test enrolling student in course"""
        self.student.enroll_in_course(self.course)
        self.assertEqual(len(self.student.courses), 1)
        self.assertEqual(self.student.courses[0], self.course)

class TestStudentGroup(unittest.TestCase):
    """Tests for StudentGroup class"""
    
    def setUp(self):
        self.group = StudentGroup("Test Group")
        self.student = Student("John", "Doe")
        self.session_factory = SessionFactory()
        course_factory = CourseFactory()
        self.course_type = course_factory.create_course("programming")
        self.teacher = Lecturer("Dr. Test")
    
    def test_group_creation(self):
        """Test group creation"""
        self.assertEqual(self.group.name, "Test Group")
        self.assertEqual(len(self.group.students), 0)
        self.assertEqual(len(self.group.sessions), 0)
        self.assertEqual(len(self.group.courseworks), 0)
    
    def test_add_student(self):
        """Test adding student to group"""
        self.group.add_student(self.student)
        self.assertEqual(len(self.group.students), 1)
        self.assertEqual(self.student.group, self.group)
    
    def test_add_session_no_conflict(self):
        """Test adding session without conflict"""
        session = self.session_factory.create_session("lecture", "Monday 9:00", "Room 101", self.teacher)
        result = self.group.add_session(session)
        self.assertTrue(result)
        self.assertEqual(len(self.group.sessions), 1)
    
    def test_add_session_with_conflict(self):
        """Test adding session with time conflict"""
        session1 = self.session_factory.create_session("lecture", "Monday 9:00", "Room 101", self.teacher)
        session2 = self.session_factory.create_session("practical", "Monday 9:00", "Lab 1", self.teacher)
        
        result1 = self.group.add_session(session1)
        result2 = self.group.add_session(session2)
        
        self.assertTrue(result1)
        self.assertFalse(result2)  # Time conflict
        self.assertEqual(len(self.group.sessions), 1)

class TestCoursework(unittest.TestCase):
    """Tests for coursework classes"""
    
    def setUp(self):
        self.mentor = ExternalMentor("Mentor Test")
    
    def test_online_coursework(self):
        """Test online coursework"""
        coursework = OnlineCourseWork("Online Project", self.mentor)
        self.assertEqual(coursework.title, "Online Project")
        self.assertFalse(coursework.submitted)
        
        coursework.submit("test_file.pdf")
        self.assertTrue(coursework.submitted)
    
    def test_github_coursework(self):
        """Test GitHub coursework"""
        coursework = GitHubCourseWork("GitHub Project", self.mentor)
        self.assertEqual(coursework.title, "GitHub Project")
        self.assertFalse(coursework.submitted)
        
        coursework.submit("https://github.com/test/repo")
        self.assertTrue(coursework.submitted)

class TestIntegration(unittest.TestCase):
    """Integration tests"""
    
    def setUp(self):
        self.session_factory = SessionFactory()
        self.course_factory = CourseFactory()
        self.lecturer = Lecturer("Dr. Test")
        self.assistant = Assistant("As. Test")
        self.mentor = ExternalMentor("Mentor Test")
    
    def test_complete_course_enrollment(self):
        """Test complete course enrollment process"""
        course_type = self.course_factory.create_course("programming")
        course = Course("Programming", course_type, self.session_factory)
        
        course.add_lecture("Monday 9:00", "Audience 101", self.lecturer)
        course.add_practical("Wednesday 14:00", "Lab 1", self.assistant)
        course.set_coursework("Final Project", self.mentor)
        
        group = StudentGroup("Test Group")
        student = Student("John", "Doe")
        group.add_student(student)
        
        result = group.enroll_in_course(course)
        self.assertTrue(result)
        
        self.assertEqual(len(group.sessions), 2)
        self.assertEqual(len(group.courseworks), 1)
        self.assertEqual(len(student.courses), 1)
        self.assertEqual(student.courses[0].name, "Programming")
    
    def test_teacher_restrictions(self):
        """Test teacher type restrictions"""
        assistant = Assistant("As. Test")
        mentor = ExternalMentor("Mentor Test")
        
        course_type = self.course_factory.create_course("programming")
        course = Course("Test Course", course_type, self.session_factory)
        
        practical = course.add_practical("Monday 14:00", "Lab 1", assistant)
        self.assertIsInstance(practical, PracticalSession)
        
        coursework = course.set_coursework("Test Project", mentor)
        self.assertIsNotNone(coursework)

def run_tests():
    """Run all tests"""
    print("RUNNING UNIT TESTS\n")
    
    test_suite = unittest.TestSuite()
    
    test_suite.addTest(unittest.makeSuite(TestTeachers))
    test_suite.addTest(unittest.makeSuite(TestSessionFactory))
    test_suite.addTest(unittest.makeSuite(TestCourseworkFactory))
    test_suite.addTest(unittest.makeSuite(TestCourse))
    test_suite.addTest(unittest.makeSuite(TestStudent))
    test_suite.addTest(unittest.makeSuite(TestStudentGroup))
    test_suite.addTest(unittest.makeSuite(TestCoursework))
    test_suite.addTest(unittest.makeSuite(TestIntegration))
    
    runner = unittest.TextTestRunner(verbosity=2)
    result = runner.run(test_suite)
    
    print(f"\nTEST RESULTS:")
    print(f"Total tests: {result.testsRun}")
    print(f"Passed: {result.testsRun - len(result.failures) - len(result.errors)}")
    print(f"Failed: {len(result.failures)}")
    print(f"Errors: {len(result.errors)}")
    
    if result.wasSuccessful():
        print("ALL TESTS PASSED!")
    else:
        print("THERE ARE TEST FAILURES")

if __name__ == "__main__":
    run_tests()