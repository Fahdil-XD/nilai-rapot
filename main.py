import tkinter as tk
from src.ui.tk_view import TkView
from src.gateways.mysql_gateway import MySQLGateway
from src.usecases.student_usecase import StudentUsecase
from src.presenter.student_presenter import StudentPresenter

def main():
    gateway = MySQLGateway()
    usecase = StudentUsecase(gateway)

    root = tk.Tk()
    view = TkView(root)
    presenter = StudentPresenter(usecase, view)

    view.on_add_student = presenter.add_student
    view.on_update_student = presenter.update_student
    view.on_delete_student = presenter.delete_student
    view.on_add_grade = presenter.add_grade
    view.on_show_grades = presenter.get_grades

    presenter.load_students()

    root.protocol('WM_DELETE_WINDOW', lambda: (gateway.close(), root.destroy()))
    root.mainloop()

if __name__ == '__main__':
    main()
