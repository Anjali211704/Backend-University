
from flask import Flask, request, jsonify

app = Flask(__name__)

students = [
    {"id": 1, "name": "Aarav", "branch": "CSE"},
    {"id": 2, "name": "Diya", "branch": "ECE"},
    {"id": 3, "name": "Rohan", "branch": "IT"},
    {"id": 4, "name": "Anjali", "branch": "CSE"}
]

# Home route
@app.route("/")
def home():
    return "Flask API is running"

# GET request with query parameter
@app.route("/hello", methods=["GET"])
def hello():
    name = request.args.get("name", "Guest")
    return jsonify({"message": f"Hello {name}"})

# Receive JSON data
@app.route("/student", methods=["POST"])
def student():
    data = request.get_json()

    return jsonify({
        "message": "Student data received",
        "student": data
    })

# GET all students
@app.route("/students", methods=["GET"])
def get_students():
    return jsonify(students)

# GET student by ID
@app.route("/students/<int:student_id>")
def get_student(student_id):
    for student in students:
        if student["id"] == student_id:
            return jsonify(student)

    return jsonify({"error": "Student not found"}), 404

# POST a new student
@app.route("/students", methods=["POST"])
def add_student():
    data = request.get_json(silent=True)

    if not data or not all(
        key in data for key in ["name", "branch"]
    ):
        return jsonify({"error": "Invalid student data"}), 400

    new_student = {
        "id": max(s["id"] for s in students) + 1,
        "name": data["name"],
        "branch": data["branch"]
    }

    students.append(new_student)

    return jsonify(new_student), 201

if __name__ == "__main__":
    app.run(debug=True, port=5000)
