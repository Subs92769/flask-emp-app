
from flask import Flask, jsonify

app = Flask(__name__)

# Employee data
employees = [
    {"id": 1, "name": "Rahul", "department": "IT"},
    {"id": 2, "name": "Priya", "department": "HR"},
    {"id": 3, "name": "Amit", "department": "Finance"}
]


# Home route
@app.route("/")
def home():
    return jsonify({
        "message": "Welcome to Employee Management API",
        "status": "Running"
    })


# Get all employees
@app.route("/employees")
def get_employees():
    return jsonify(employees)


# Health check for Jenkins
@app.route("/health")
def health():
    return jsonify({
        "status": "Healthy",
        "application": "Employee Management API"
    })


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=False)
