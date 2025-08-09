from flask import Flask, render_template
import mysql.connector

app = Flask(__name__)

# Database connection
def get_db_connection():
    conn = mysql.connector.connect(
        #host="3.87.182.126",
        host="localhost",
        user="root",
        password="Subhash@3",
        database="patient_db"
    )
    return conn

@app.route('/')
def index():
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT Patients_id, Name, BPM, Heart_condition, timestamp FROM patients")
    patients = cursor.fetchall()
    cursor.close()
    conn.close()
    return render_template('index.html', patients=patients)

if __name__ == "__main__":
    app.run(debug=True)
