
from datetime import datetime


class AlertManager:
    def __init__(self, alert_file="alerts.log"):
        self.alert_file = alert_file
        self.failure_counts = {}

    def check_status(self, result):
        name = result["name"]
        status = result["status"]

        if name not in self.failure_counts:
            self.failure_counts[name] = 0

        if status == "FAIL":
            self.failure_counts[name] += 1

            if self.failure_counts[name] == 2:
                message = (
                    f"ALERT: {name} failed 2 consecutive times!"
                )
                self.write_alert(message)

        elif status == "OK":
            if self.failure_counts[name] >= 2:
                message = f"RECOVERED: {name} is working again."
                self.write_alert(message)

            self.failure_counts[name] = 0

        else:
            self.failure_counts[name] = 0

    def write_alert(self, message):
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        log_message = f"[{timestamp}] {message}"

        print(log_message)

        with open(self.alert_file, "a") as file:
            file.write(log_message + "\n")






