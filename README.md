SysSentinel 🛡️
A lightweight, real-time system health monitor built in Python. It tracks CPU, RAM, and Disk usage, logs the data to a local database, and triggers alerts if system resources exceed safe thresholds.



📌 Features
Real-Time Monitoring: Continuously tracks CPU, Memory, and Disk performance.

Local Database Logging: Saves all system metrics to a local SQLite database (health_logs.db).

Threshold Alerts: Triggers automatic console warnings if CPU or RAM usage exceeds 80%.

Report Generation: Exports the collected database metrics into a clean CSV file for review.












🛠️ Tech Stack
Language: Python 3
Libraries: psutil, sqlite3, time, datetime



 How to Run
Clone this repository to your local machine.
Install the required external library:
pip install psutil
Run the monitor script:
python main.py



To stop the monitor and generate your performance report, press Ctrl + C.
