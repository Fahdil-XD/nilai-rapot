import tkinter as tk
from tkinter import ttk, messagebox

class TkView:
    def __init__(self, root):
        self.root = root
        self.root.title('Penilaian Raport Siswa')
        self.on_add_student = None
        self.on_update_student = None
        self.on_delete_student = None
        self.on_add_grade = None
        self.on_show_grades = None
        self.on_delete_grade = None

        frame = ttk.Frame(root, padding=10)
        frame.pack(fill='both', expand=True)

        form = ttk.LabelFrame(frame, text='Siswa')
        form.pack(fill='x', padx=5, pady=5)

        ttk.Label(form, text='NIM').grid(row=0, column=0)
        self.nim_entry = ttk.Entry(form)
        self.nim_entry.grid(row=0, column=1)

        ttk.Label(form, text='Nama').grid(row=1, column=0)
        self.name_entry = ttk.Entry(form)
        self.name_entry.grid(row=1, column=1)

        add_btn = ttk.Button(form, text='Tambah', command=self._on_add)
        add_btn.grid(row=2, column=0)
        upd_btn = ttk.Button(form, text='Perbarui', command=self._on_update)
        upd_btn.grid(row=2, column=1)
        del_btn = ttk.Button(form, text='Hapus', command=self._on_delete)
        del_btn.grid(row=2, column=2)

        list_frame = ttk.LabelFrame(frame, text='Daftar Siswa')
        list_frame.pack(fill='both', expand=True, padx=5, pady=5)

        self.tree = ttk.Treeview(list_frame, columns=('id','nim','name'), show='headings')
        self.tree.heading('id', text='ID')
        self.tree.heading('nim', text='NIM')
        self.tree.heading('name', text='Nama')
        self.tree.bind('<<TreeviewSelect>>', self._on_select)
        self.tree.pack(fill='both', expand=True)

        grade_frame = ttk.LabelFrame(frame, text='Nilai')
        grade_frame.pack(fill='x', padx=5, pady=5)

        ttk.Label(grade_frame, text='Mata Pelajaran').grid(row=0, column=0)
        self.subject_entry = ttk.Entry(grade_frame)
        self.subject_entry.grid(row=0, column=1)
        ttk.Label(grade_frame, text='Nilai').grid(row=1, column=0)
        self.grade_entry = ttk.Entry(grade_frame)
        self.grade_entry.grid(row=1, column=1)
        addg_btn = ttk.Button(grade_frame, text='Tambah Nilai', command=self._on_add_grade)
        addg_btn.grid(row=2, column=0)
        showg_btn = ttk.Button(grade_frame, text='Lihat Nilai', command=self._on_show_grades)
        showg_btn.grid(row=2, column=1)

        self.grades_list = tk.Listbox(frame)
        self.grades_list.pack(fill='both', expand=True, padx=5, pady=5)

    def show_students(self, students):
        for i in self.tree.get_children():
            self.tree.delete(i)
        for s in students:
            self.tree.insert('', 'end', values=(s.id, s.nim, s.name))

    def show_grades(self, grades):
        self.grades_list.delete(0, 'end')
        for g in grades:
            self.grades_list.insert('end', f"{g.subject}: {g.grade} (id:{g.id})")

    def show_error(self, msg):
        messagebox.showerror('Kesalahan', msg)

    def on_student_added(self, sid):
        messagebox.showinfo('Sukses', f'Siswa berhasil ditambahkan dengan ID {sid}')

    def on_grade_added(self):
        messagebox.showinfo('Sukses', 'Nilai berhasil ditambahkan')

    def on_grade_deleted(self):
        messagebox.showinfo('Sukses', 'Nilai berhasil dihapus')

    def _on_add(self):
        nim = self.nim_entry.get()
        name = self.name_entry.get()
        if self.on_add_student:
            self.on_add_student(nim, name)

    def _on_update(self):
        sel = self.tree.selection()
        if not sel:
            self.show_error('Pilih siswa terlebih dahulu')
            return
        vals = self.tree.item(sel[0])['values']
        student_id = vals[0]
        nim = self.nim_entry.get()
        name = self.name_entry.get()
        if self.on_update_student:
            self.on_update_student(student_id, nim, name)

    def _on_delete(self):
        sel = self.tree.selection()
        if not sel:
            self.show_error('Pilih siswa terlebih dahulu')
            return
        vals = self.tree.item(sel[0])['values']
        student_id = vals[0]
        if self.on_delete_student:
            self.on_delete_student(student_id)

    def _on_add_grade(self):
        sel = self.tree.selection()
        if not sel:
            self.show_error('Pilih siswa terlebih dahulu')
            return
        student_id = self.tree.item(sel[0])['values'][0]
        subject = self.subject_entry.get()
        grade = self.grade_entry.get()
        if self.on_add_grade:
            self.on_add_grade(student_id, subject, grade)

    def _on_show_grades(self):
        sel = self.tree.selection()
        if not sel:
            self.show_error('Pilih siswa terlebih dahulu')
            return
        student_id = self.tree.item(sel[0])['values'][0]
        if self.on_show_grades:
            self.on_show_grades(student_id)

    def _on_select(self, event):
        sel = self.tree.selection()
        if not sel:
            return
        vals = self.tree.item(sel[0])['values']
        self.nim_entry.delete(0,'end')
        self.nim_entry.insert(0, vals[1])
        self.name_entry.delete(0,'end')
        self.name_entry.insert(0, vals[2])
