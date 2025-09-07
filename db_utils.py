
import mysql.connector
from config import DB_CONFIG

def validate_license(license_no):
    conn = mysql.connector.connect(**DB_CONFIG)
    cursor = conn.cursor()
    cursor.execute("SELECT name, dob, expiry_date FROM license_data WHERE license_no = %s", (license_no,))
    result = cursor.fetchone()
    conn.close()
    return result
