from datetime import datetime
import threading
import time

# Global list to store reminders
reminders = []

def add_reminder(message, time_str):
    """
    Add a new reminder.
    message: Reminder text
    time_str: "YYYY-MM-DD HH:MM"
    """
    try:
        reminder_time = datetime.strptime(time_str, "%Y-%m-%d %H:%M")
        reminders.append({"message": message, "time": reminder_time, "done": False})
        print(f"✅ Reminder added: {message} at {reminder_time}")
    except ValueError:
        print("❌ Invalid datetime format! Use YYYY-MM-DD HH:MM")

def check_reminders():
    """
    Continuously check reminders and print notification when time reached.
    """
    while True:
        now = datetime.now()
        for r in reminders:
            if not r.get("done") and now >= r["time"]:
                print(f"🔔 Reminder: {r['message']} at {r['time']}")
                r["done"] = True
        time.sleep(10)  # Check every 10 seconds

def start_reminder_checker():
    """
    Start background thread for checking reminders
    """
    threading.Thread(target=check_reminders, daemon=True).start()