class StudentPresenter:
    def __init__(self, usecase, view):
        self.usecase = usecase
        self.view = view

    def load_students(self):
        students = self.usecase.list_students()
        self.view.show_students(students)

    def add_student(self, nim, name):
        try:
            sid = self.usecase.create_student(nim, name)
            self.view.on_student_added(sid)
            self.load_students()
        except Exception as e:
            self.view.show_error(str(e))

    def update_student(self, student_id, nim, name):
        try:
            self.usecase.update_student(student_id, nim, name)
            self.load_students()
        except Exception as e:
            self.view.show_error(str(e))

    def delete_student(self, student_id):
        try:
            self.usecase.delete_student(student_id)
            self.load_students()
        except Exception as e:
            self.view.show_error(str(e))

    def add_grade(self, student_id, subject, grade):
        try:
            self.usecase.add_grade(student_id, subject, float(grade))
            self.view.on_grade_added()
        except Exception as e:
            self.view.show_error(str(e))

    def get_grades(self, student_id):
        try:
            grades = self.usecase.get_grades(student_id)
            self.view.show_grades(grades)
        except Exception as e:
            self.view.show_error(str(e))

    def delete_grade(self, grade_id):
        try:
            self.usecase.delete_grade(grade_id)
            self.view.on_grade_deleted()
        except Exception as e:
            self.view.show_error(str(e))
