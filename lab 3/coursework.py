class CourseWork:
    def __init__(self, title, supervisor):
        self.title = title
        self.supervisor = supervisor
        self.submitted = False
        print(f"CourseWork was created: {title}")

class OnlineCourseWork(CourseWork):
    def submit(self, file_name):
        print(f"Load file: {file_name}")
        self.submitted = True

class GitHubCourseWork(CourseWork):
    def submit(self, repo_link):
        print(f"Add repository: {repo_link}")
        self.submitted = True