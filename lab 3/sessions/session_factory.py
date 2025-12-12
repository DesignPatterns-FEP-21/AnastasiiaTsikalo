from sessions.session import LectureSession, PracticalSession

class SessionFactory:
    def create_session(self, session_type, time, room, teacher):
        if session_type == "lecture":
            print(f"Lecture created at {time}")
            return LectureSession(time, room, teacher)
        elif session_type == "practical":
            print(f"Practical created at {time}")
            return PracticalSession(time, room, teacher)
        else:
            raise ValueError("Unknown type of session")