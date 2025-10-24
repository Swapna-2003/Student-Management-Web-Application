from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

# Global list to store students
students = []
next_id = 1  # Auto-increment ID

@app.route('/')
def index():
    """Redirect to /students"""
    return redirect(url_for('show_students'))

@app.route('/students', methods=['GET', 'POST'])
def show_students():
    global next_id
    message = ""

    if request.method == 'POST':
        name = request.form.get('name')
        if name:
            students.append({"id": next_id, "name": name})
            message = f"Student '{name}' added successfully!"
            next_id += 1
        else:
            message = "Name cannot be empty."

    return render_template("students.html", students=students, message=message)

@app.route('/delete/<int:id>')
def delete_student(id):
    global students
    deleted_name = None
    for student in students:
        if student["id"] == id:
            deleted_name = student["name"]
            students.remove(student)
            break
    message = f"Student '{deleted_name}' deleted successfully!" if deleted_name else "Student not found."
    return render_template("students.html", students=students, message=message)

if __name__ == '__main__':
    app.run(debug=True)

