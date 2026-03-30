from logic import add_reminder, start_reminder_checker
import time

# Start background reminder checker
start_reminder_checker()

print("🔹 Backend + Reminder System Running 🔹")

# Example reminders
add_reminder("Take Vitamin C", "2026-03-30 15:30")
add_reminder("Medicine A", "2026-03-30 16:00")
add_reminder("Doctor Appointment", "2026-03-30 17:00")

# Keep script running so background thread works
while True:
    time.sleep(60)