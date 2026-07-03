from flask import Flask, render_template, request, redirect, url_for, flash
import pyodbc

app = Flask(__name__)
app.secret_key = "hospital-system-key"

# DATABASE CONNECTION
def get_connection():
    server = r'localhost\SQLEXPRESS'
    database = 'HospitalDB'

    conn_str = (
        'DRIVER={ODBC Driver 17 for SQL Server};'
        f'SERVER={server};'
        f'DATABASE={database};'
        'Trusted_Connection=yes;'
    )

    try:
        return pyodbc.connect(conn_str)
    except Exception as e:
        print("DB Error:", e)
        return None


# HOME PAGE
@app.route('/')
def index():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM Patients")
    patients = cursor.fetchall()
    conn.close()
    return render_template("index.html", patients=patients)


# ADD PAGE
@app.route('/add')
def add():
    return render_template("add_patient.html")


# SAVE PATIENT
@app.route('/save', methods=['POST'])
def save():
    name = request.form['name']
    age = request.form['age']
    gender = request.form['gender']
    disease = request.form['disease']
    email = request.form['email']

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO Patients (Name, Age, Gender, Disease, Email)
        VALUES (?, ?, ?, ?, ?)
    """, (name, age, gender, disease, email))

    conn.commit()
    conn.close()

    return redirect(url_for('index'))


# DELETE PATIENT
@app.route('/delete/<int:id>')
def delete(id):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("DELETE FROM Patients WHERE PatientID = ?", (id,))
    conn.commit()
    conn.close()

    return redirect(url_for('index'))


if __name__ == "__main__":
    app.run(debug=True)