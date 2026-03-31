import time
from threading import Thread

from playsound import playsound  # For alarm sound

# ----------------------------
# List of reminders
# Each reminder = {"message": str, "time": "HH:MM"}
reminders = [
    {"message": "Take Vitamin C", "time": "15:30"},
    {"message": "Medicine A", "time": "16:00"},
    {"message": "Medicine B", "time": "16:30"}
]

# ----------------------------
# Function to check and trigger reminders
def check_reminders():
    triggered = set()  # to avoid multiple alarms for same reminder

    while True:
        current_time = time.strftime("%H:%M")
        for reminder in reminders:
            # Only trigger once per time
            if reminder["time"] == current_time and reminder["time"] not in triggered:
                print(f"🔔 Reminder: {reminder['message']}")
                try:
                    playsound("alarm.mp3")  # Make sure alarm.mp3 is in backend folder
                except:
                    print("⚠️ Alarm sound file missing or error playing sound")
                triggered.add(reminder["time"])
        time.sleep(10)  # Check every 10 seconds

# ----------------------------
# Function to add a new reminder dynamically
def add_reminder(message, time_str):
    reminders.append({"message": message, "time": time_str})
    print(f"✅ New reminder added: '{message}' at {time_str}")

# ----------------------------
# Function to start reminder system in a separate thread
def start_reminder_system():
    reminder_thread = Thread(target=check_reminders)
    reminder_thread.daemon = True  # allows program to exit even if thread is running
    reminder_thread.start()

# ----------------------------
# If logic.py run directly (for testing)
if __name__ == "__main__":
    print("🔹 Backend + Reminder System Running 🔹")
    start_reminder_system()

    # Example: dynamically add a reminder while running
    add_reminder("Take Vitamin D", "18:30")

    # Keep main program running
    while True:
        time.sleep(1)