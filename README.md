Simple desktop application for student report grades using Tkinter, MySQL, MVP and Clean Architecture.

Setup:
1. Install Python 3.8+ and pip.
2. Create MySQL database and run the SQL in `db/schema.sql`.
3. Install dependencies:
   pip install -r requirements.txt
4. Configure `config.py` with your DB credentials.
5. Run: python main.py

To build executable (Windows example):
   pip install pyinstaller
   pyinstaller --onefile --windowed main.py
