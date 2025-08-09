import mysql.connector
from datetime import datetime

# Function to convert heart sound file to binary data
def convert_to_binary(filename):
    with open(filename, 'rb') as file:
        binary_data = file.read()
    return binary_data

# Connect to MySQL database
conn = mysql.connector.connect(
    host="54.85.15.172",
    user="root",             # Replace with your MySQL username
    password="Subhash@3",    # Replace with your MySQL password
    database="patient_db"    # The database we created earlier
)
cursor = conn.cursor()

# Function to store a patient record in the database
def store_patient(name, bpm, heart_condition, heart_sound_filename):
    try:
        heart_sound_binary = convert_to_binary(heart_sound_filename)
        current_timestamp = datetime.now()  # Get the current date and time

        # Print debug information
        print(f"Storing patient: {name}, BPM: {bpm}, Condition: {heart_condition}")

        sql = '''
        INSERT INTO patients (name, bpm, heart_condition, heart_sound, timestamp)
        VALUES (%s, %s, %s, %s, %s)
        '''
        cursor.execute(sql, (name, bpm, heart_condition, heart_sound_binary, current_timestamp))
        conn.commit()
        print(f"Stored patient: {name} successfully.")

    except Exception as e:
        print(f"Error storing patient {name}: {e}")

# Example: Storing patient data with absolute paths for testing
store_patient("subhash", 75, "Normal", r"C:\Users\subha\Digital-stethoscope--Major_project-main\Digital-stethoscope--Major_project-main\app\database\heart_sound1.wav")
store_patient("harsha", 95, "Abnormal", r"C:\Users\subha\Digital-stethoscope--Major_project-main\Digital-stethoscope--Major_project-main\app\database\heart_sound2.wav")


# Close the database connection
cursor.close()
conn.close()
