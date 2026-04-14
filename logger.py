import csv
import os
import time

class DrowsinessLogger:
    def __init__(self, filename="drowsiness_events.csv"):
        self.filename = filename
        self._init_csv()

    def _init_csv(self):
        # Create CSV and write headers if it doesn't exist
        file_exists = os.path.isfile(self.filename)
        with open(self.filename, mode='a', newline='') as file:
            writer = csv.writer(file)
            if not file_exists:
                writer.writerow(["Timestamp", "EAR_Value", "Event_Type"])

    def log_event(self, ear_value, event_type="Drowsy"):
        timestamp = time.strftime("%Y-%m-%d %H:%M:%S")
        with open(self.filename, mode='a', newline='') as file:
            writer = csv.writer(file)
            writer.writerow([timestamp, round(ear_value, 4), event_type])
        print(f"[IoT Simul] Logged -> {timestamp} | EAR: {ear_value:.4f} | Event: {event_type}")
