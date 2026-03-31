from logic import start_reminder_system, add_reminder
import time

# ----------------------------
# Start the reminder system
print("🔹 Backend + Medicine Reminder System Running 🔹")
start_reminder_system()

# ----------------------------
# Example: Add dynamic reminders if needed
# You can comment out or modify these lines
add_reminder("Take Vitamin D", "18:30")
add_reminder("Take Medicine C", "19:00")

# ----------------------------
# Keep the backend running
try:
    while True:
        time.sleep(1)  # Keeps the program alive
except KeyboardInterrupt:
    print("\n🛑 Reminder System Stopped by User")