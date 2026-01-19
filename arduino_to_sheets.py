import serial
import time
import gspread
from oauth2client.service_account import ServiceAccountCredentials
from datetime import datetime

# ---------- SERIAL CONFIG ----------
SERIAL_PORT = "COM15"     # Change if needed
BAUD_RATE = 9600

# ---------- GOOGLE SHEETS AUTH ----------
scope = [
    "https://spreadsheets.google.com/feeds",
    "https://www.googleapis.com/auth/drive"
]

creds = ServiceAccountCredentials.from_json_keyfile_name(
    "credentials.json", scope
)

client = gspread.authorize(creds)
sheet = client.open_by_url(
    "https://docs.google.com/spreadsheets/d/1JBOH9fZm9889JItDhWMvmhzgM9X9fMUSMPxtzg424co/edit?gid=0#gid=0"
).sheet1

# ---------- SERIAL CONNECTION ----------
ser = serial.Serial(SERIAL_PORT, BAUD_RATE)
time.sleep(2)

print("Logging started...")

while True:
    line = ser.readline().decode().strip()

    if line == "ERROR":
        continue

    try:
        temp, hum = line.split(",")
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        sheet.append_row([timestamp, temp, hum])
        print(timestamp, temp, hum)

    except Exception as e:
        print("Error:", e)

    time.sleep(2)