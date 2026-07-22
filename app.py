from flask import Flask, render_template, request, redirect
import mysql.connector

app = Flask(__name__)

# ----------------------------
# MySQL Database Connection
# ----------------------------
db = mysql.connector.connect(
    host="localhost",
    user="root",
    password="Root@123",
    database="smart_campus"
)

cursor = db.cursor()

# ----------------------------
# Home Page
# ----------------------------
@app.route("/")
def home():
    return render_template("index.html")


# ----------------------------
# Student Registration Page
# ----------------------------
@app.route("/student_register")
def student_register():
    return render_template("student_register.html")


# ----------------------------
# Save Student Data
# ----------------------------
@app.route("/register", methods=["POST"])
def register():

    full_name = request.form["full_name"]
    roll_number = request.form["roll_number"]
    email = request.form["email"]
    phone = request.form["phone"]
    branch = request.form["branch"]
    cgpa = request.form["cgpa"]
    password = request.form["password"]

    sql = """
    INSERT INTO students
    (full_name, roll_number, email, phone, branch, cgpa, password)
    VALUES (%s,%s,%s,%s,%s,%s,%s)
    """

    values = (
        full_name,
        roll_number,
        email,
        phone,
        branch,
        cgpa,
        password
    )

    cursor.execute(sql, values)
    db.commit()

    return "Student Registered Successfully!"


# ----------------------------
# Company Registration Page
# ----------------------------
@app.route("/company_register")
def company_register():
    return render_template("company_register.html")


# ----------------------------
# Save Company Data
# ----------------------------
@app.route("/company_register", methods=["POST"])
def company_register_data():

    company_name = request.form["company_name"]
    hr_name = request.form["hr_name"]
    email = request.form["email"]
    phone = request.form["phone"]
    location = request.form["location"]
    password = request.form["password"]

    sql = """
    INSERT INTO companies
    (company_name, hr_name, email, phone, location, password)
    VALUES (%s,%s,%s,%s,%s,%s)
    """

    values = (
        company_name,
        hr_name,
        email,
        phone,
        location,
        password
    )

    cursor.execute(sql, values)
    db.commit()

    return "Company Registered Successfully!"
@app.route("/post_job")
def post_job():
    return render_template("post_job.html")


@app.route("/admin_login")
def admin_login():
    return render_template("admin_login.html")


@app.route("/admin_login", methods=["POST"])
def admin_login_post():

    username = request.form["username"]
    password = request.form["password"]

    if username == "admin" and password == "admin123":
        return render_template("admin_dashboard.html")

    return "Invalid Username or Password"

@app.route("/view_students")
def view_students():

    cursor.execute("SELECT * FROM students")
    students = cursor.fetchall()

    return render_template("view_students.html", students=students)


@app.route("/view_companies")
def view_companies():

    cursor.execute("SELECT * FROM companies")
    companies = cursor.fetchall()

    return render_template(
        "view_companies.html",
        companies=companies
    )
# -------------------------
# Student Login Page
# -------------------------
@app.route("/student_login", methods=["GET"])
def student_login():
    return render_template("student_login.html")


# -------------------------
# Verify Student Login
# -------------------------
@app.route("/student_login", methods=["POST"])
def student_login_check():

    email = request.form["email"]
    password = request.form["password"]

    sql = "SELECT * FROM students WHERE email=%s AND password=%s"
    values = (email, password)

    cursor.execute(sql, values)

    student = cursor.fetchone()

    if student:
       return render_template(
        "student_dashboard.html",
        student_name=student[1]
       )
    else:
       return "Invalid Email or Password!"
@app.route("/student_profile")
def student_profile():

    cursor.execute("SELECT * FROM students LIMIT 1")
    student = cursor.fetchone()

    return render_template(
        "student_profile.html",
        student=student
    )
@app.route("/student_dashboard")
def student_dashboard():

    cursor.execute("SELECT * FROM students LIMIT 1")
    student = cursor.fetchone()

    return render_template(
        "student_dashboard.html",
        student_name=student[1]
    )
# -------------------------
# Company Login Page
# -------------------------
@app.route("/company_login")
def company_login():
    return render_template("company_login.html")


# -------------------------
# Check Company Login
# -------------------------
@app.route("/company_login", methods=["POST"])
def company_login_check():

    email = request.form["email"]
    password = request.form["password"]

    sql = """
    SELECT * FROM companies
    WHERE email=%s AND password=%s
    """

    cursor.execute(sql, (email, password))

    company = cursor.fetchone()

    if company:
        return render_template("company_dashboard.html", company=company)
    else:
        return "Invalid Email or Password"
@app.route("/company_dashboard")
def company_dashboard():

    cursor.execute("SELECT * FROM companies LIMIT 1")
    company = cursor.fetchone()

    return render_template(
        "company_dashboard.html",
        company=company
    )
@app.route("/view_jobs")
def view_jobs():

    cursor.execute("SELECT * FROM jobs")
    jobs = cursor.fetchall()

    return render_template("view_jobs.html", jobs=jobs)
@app.route("/post_job", methods=["POST"])
def save_job():

    company_name = request.form["company_name"]
    job_role = request.form["job_role"]
    location = request.form["location"]
    salary = request.form["salary"]
    cgpa = request.form["cgpa"]

    sql = """
    INSERT INTO jobs
    (company_name, job_role, location, salary, cgpa)
    VALUES (%s,%s,%s,%s,%s)
    """

    values = (
        company_name,
        job_role,
        location,
        salary,
        cgpa
    )

    cursor.execute(sql, values)
    db.commit()

    return redirect("/company_dashboard")
@app.route("/available_jobs")
def available_jobs():

    cursor.execute("SELECT * FROM jobs")
    jobs = cursor.fetchall()

    return render_template(
        "available_jobs.html",
        jobs=jobs
    )
@app.route("/apply_job", methods=["POST"])
def apply_job():

    company_name = request.form["company_name"]
    job_role = request.form["job_role"]

    # Temporary student email
    student_email = "bogadibhavana11@gmail.com"

    sql = """
    INSERT INTO applications
    (student_email, company_name, job_role, status)
    VALUES (%s,%s,%s,%s)
    """

    values = (
        student_email,
        company_name,
        job_role,
        "Applied"
    )

    cursor.execute(sql, values)
    db.commit()

    return redirect("/my_applications")
@app.route("/my_applications")
def my_applications():

    student_email = "bogadibhavana11@gmail.com"

    sql = """
    SELECT * FROM applications
    WHERE student_email=%s
    """

    cursor.execute(sql, (student_email,))
    applications = cursor.fetchall()

    return render_template(
        "my_applications.html",
        applications=applications
    )
@app.route("/view_applications")
def view_applications():

    cursor.execute("""
        SELECT company_name, student_email, job_role, status
        FROM applications
    """)

    applications = cursor.fetchall()

    return render_template(
        "view_applications.html",
        applications=applications
    )
@app.route("/approve/<student_email>")
def approve(student_email):

    cursor.execute(
        "UPDATE applications SET status='Approved' WHERE student_email=%s",
        (student_email,)
    )
    db.commit()

    return redirect("/view_applications")


@app.route("/reject/<student_email>")
def reject(student_email):

    cursor.execute(
        "UPDATE applications SET status='Rejected' WHERE student_email=%s",
        (student_email,)
    )
    db.commit()

    return redirect("/view_applications")
# ----------------------------
# Run Flask App
# ----------------------------
if __name__ == "__main__":
    app.run(debug=True)