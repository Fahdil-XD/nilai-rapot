class Student:
    def __init__(self, id=None, nim='', name=''):
        self.id = id
        self.nim = nim
        self.name = name

class Grade:
    def __init__(self, id=None, student_id=None, subject='', grade=0.0):
        self.id = id
        self.student_id = student_id
        self.subject = subject
        self.grade = grade
