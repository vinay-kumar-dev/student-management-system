from flask import Flask, render_template, request, redirect
import sqlite3

app = Flask(__name__)

# Create Database Table
conn = sqlite3.connect('students.db')
conn.execute('''
CREATE TABLE IF NOT EXISTS students(
id INTEGER PRIMARY KEY AUTOINCREMENT,
name TEXT,
age TEXT,
course TEXT
)
''')
conn.close()


# Home Page
@app.route('/')
def home():

    search = request.args.get('search')

    conn = sqlite3.connect('students.db')
    cursor = conn.cursor()

    if search:

        cursor.execute(
            "SELECT * FROM students WHERE name LIKE ?",
            ('%' + search + '%',)
        )

    else:

        cursor.execute("SELECT * FROM students")

    students = cursor.fetchall()

    conn.close()

    return render_template(
        'index.html',
        students=students
    )


# Add Student
@app.route('/add', methods=['POST'])
def add_student():

    name = request.form['name']
    age = request.form['age']
    course = request.form['course']

    conn = sqlite3.connect('students.db')
    cursor = conn.cursor()

    cursor.execute(
        "INSERT INTO students(name, age, course) VALUES (?, ?, ?)",
        (name, age, course)
    )

    conn.commit()
    conn.close()

    return redirect('/')


# Edit Student Page
@app.route('/edit/<int:id>')
def edit_student(id):

    conn = sqlite3.connect('students.db')
    cursor = conn.cursor()

    cursor.execute(
        "SELECT * FROM students WHERE id=?",
        (id,)
    )

    student = cursor.fetchone()

    conn.close()

    return render_template('edit.html', student=student)


# Update Student
@app.route('/update/<int:id>', methods=['POST'])
def update_student(id):

    name = request.form['name']
    age = request.form['age']
    course = request.form['course']

    conn = sqlite3.connect('students.db')
    cursor = conn.cursor()

    cursor.execute(
        "UPDATE students SET name=?, age=?, course=? WHERE id=?",
        (name, age, course, id)
    )

    conn.commit()
    conn.close()

    return redirect('/')


# Delete Student
@app.route('/delete/<int:id>')
def delete_student(id):

    conn = sqlite3.connect('students.db')
    cursor = conn.cursor()

    cursor.execute(
        "DELETE FROM students WHERE id=?",
        (id,)
    )

    conn.commit()
    conn.close()

    return redirect('/')


if __name__ == '__main__':
    app.run(debug=True)