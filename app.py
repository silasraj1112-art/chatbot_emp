from flask import Flask, request, jsonify
import mysql.connector

app = Flask(__name__)

# MYSQL CONNECTION
db = mysql.connector.connect(
    host="localhost",
    user="root",
    password="",
    database="employee_db"
)

cursor = db.cursor(dictionary=True)


# HOME PAGE
@app.route("/")
def home():

    return """
    <!DOCTYPE html>
    <html>
    <head>
        <title>Employee Chatbot</title>

        <style>

            body{
                font-family: Arial;
                background:#f2f2f2;
                padding:40px;
            }

            .chat-box{
                width:500px;
                background:white;
                padding:20px;
                border-radius:10px;
            }

            input{
                width:80%;
                padding:10px;
            }

            button{
                padding:10px;
            }

            #result{
                margin-top:20px;
                background:#eee;
                padding:15px;
                border-radius:10px;
            }

        </style>
    </head>

    <body>

    <div class="chat-box">

        <h2>Employee Chatbot</h2>

        <input type="text" id="question" placeholder="Ask employee details">

        <button onclick="askBot()">Send</button>

        <div id="result"></div>

    </div>

    <script>

    async function askBot(){

        let question = document.getElementById("question").value;

        let response = await fetch("/chat",{
            method:"POST",
            headers:{
                "Content-Type":"application/json"
            },
            body:JSON.stringify({
                question:question
            })
        });

        let data = await response.json();

        document.getElementById("result").innerHTML = data.answer;
    }

    </script>

    </body>
    </html>
    """


# ADMIN PAGE
@app.route("/admin")
def admin():

    return """
    <!DOCTYPE html>
    <html>
    <head>
        <title>Admin Page</title>

        <style>

            body{
                font-family: Arial;
                background:#f2f2f2;
                padding:40px;
            }

            form{
                width:400px;
                background:white;
                padding:20px;
                border-radius:10px;
            }

            input{
                width:100%;
                padding:10px;
                margin-top:10px;
            }

            button{
                margin-top:15px;
                padding:10px;
                width:100%;
                background:blue;
                color:white;
                border:none;
            }

        </style>
    </head>

    <body>

    <h2>Employee Admin Form</h2>

    <form action="/add_employee" method="POST">

        <input type="text" name="name" placeholder="Employee Name" required>

        <input type="text" name="department" placeholder="Department" required>

        <input type="text" name="salary" placeholder="Salary" required>

        <input type="email" name="email" placeholder="Email" required>

        <button type="submit">Save Employee</button>

    </form>

    </body>
    </html>
    """


# ADD EMPLOYEE
@app.route("/add_employee", methods=["POST"])
def add_employee():

    name = request.form["name"]
    department = request.form["department"]
    salary = request.form["salary"]
    email = request.form["email"]

    sql = """
    INSERT INTO employees(name, department, salary, email)
    VALUES(%s,%s,%s,%s)
    """

    values = (name, department, salary, email)

    cursor.execute(sql, values)

    db.commit()

    return """
    <h2>Employee Added Successfully</h2>
    <a href='/admin'>Go Back</a>
    """


# CHATBOT
@app.route("/chat", methods=["POST"])
def chat():

    data = request.json

    question = data["question"].lower()

    cursor.execute("SELECT * FROM employees")

    employees = cursor.fetchall()

    response = "Employee not found"

    for emp in employees:

        if emp["name"].lower() in question:

            response = f"""
            <h3>Employee Details</h3>

            Name: {emp['name']}<br>
            Department: {emp['department']}<br>
            Salary: {emp['salary']}<br>
            Email: {emp['email']}
            """

            break

    return jsonify({
        "answer": response
    })


if __name__ == "__main__":
    app.run(debug=True)