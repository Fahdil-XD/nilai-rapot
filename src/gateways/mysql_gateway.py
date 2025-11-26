import mysql.connector
from config import DB_CONFIG
from src.entities.student import Student, Grade

class MySQLGateway:
    def __init__(self):
        self.conn = mysql.connector.connect(**DB_CONFIG)
        self.conn.autocommit = True

    def close(self):
        if self.conn.is_connected():
            self.conn.close()

    def create_student(self, nim, name):
        cursor = self.conn.cursor()
        cursor.execute("INSERT INTO students (nim, name) VALUES (%s, %s)", (nim, name))
        return cursor.lastrowid

    def get_students(self):
        cursor = self.conn.cursor(dictionary=True)
        cursor.execute("SELECT * FROM students")
        rows = cursor.fetchall()
        return [Student(id=r['id'], nim=r['nim'], name=r['name']) for r in rows]

    def update_student(self, student_id, nim, name):
        cursor = self.conn.cursor()
        cursor.execute("UPDATE students SET nim=%s, name=%s WHERE id=%s", (nim, name, student_id))
        return cursor.rowcount

    def delete_student(self, student_id):
        cursor = self.conn.cursor()
        cursor.execute("DELETE FROM students WHERE id=%s", (student_id,))
        return cursor.rowcount

    def add_grade(self, student_id, subject, grade):
        cursor = self.conn.cursor()
        cursor.execute("INSERT INTO grades (student_id, subject, grade) VALUES (%s, %s, %s)", (student_id, subject, grade))
        return cursor.lastrowid

    def get_grades_for_student(self, student_id):
        cursor = self.conn.cursor(dictionary=True)
        cursor.execute("SELECT * FROM grades WHERE student_id=%s", (student_id,))
        rows = cursor.fetchall()
        return [Grade(id=r['id'], student_id=r['student_id'], subject=r['subject'], grade=r['grade']) for r in rows]

    def delete_grade(self, grade_id):
        cursor = self.conn.cursor()
        cursor.execute("DELETE FROM grades WHERE id=%s", (grade_id,))
        return cursor.rowcount
