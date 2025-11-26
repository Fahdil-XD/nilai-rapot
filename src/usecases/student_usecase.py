class StudentUsecase:
    def __init__(self, gateway):
        self.gateway = gateway

    def list_students(self):
        return self.gateway.get_students()

    def create_student(self, nim, name):
        if not nim or not name:
            raise ValueError('NIM and name required')
        return self.gateway.create_student(nim, name)

    def update_student(self, student_id, nim, name):
        return self.gateway.update_student(student_id, nim, name)

    def delete_student(self, student_id):
        return self.gateway.delete_student(student_id)

    def add_grade(self, student_id, subject, grade):
        return self.gateway.add_grade(student_id, subject, grade)

    def get_grades(self, student_id):
        return self.gateway.get_grades_for_student(student_id)

    def delete_grade(self, grade_id):
        return self.gateway.delete_grade(grade_id)
