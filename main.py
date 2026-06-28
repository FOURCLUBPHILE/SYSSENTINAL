import psutil
import time
import sqlite3
from datetime import datetime

# ==========================================
# 1. SETUP THE DATABASE
# ==========================================
# This creates a file called 'health_logs.db' in your folder.
# It will store our metrics so we can say we "logged to a local database"
conn = sqlite3.connect('health_logs.db')
cursor = conn.cursor()

# Create a table to store our data
cursor.execute('''
    CREATE TABLE IF NOT EXISTS metrics (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        timestamp TEXT,
        cpu REAL,
        ram REAL,
        disk REAL
    )
''')
conn.commit()

# ==========================================
# 2. DEFINE THE ALERT FUNCTION
# ==========================================
# This handles the "Generated threshold-based alerts" bullet point
def check_alerts(cpu, ram):
    THRESHOLD = 80.0 # Set alert limit to 80%
    if cpu > THRESHOLD:
        print(f"   🚨 ALERT: CPU usage is high at {cpu}%!")
    if ram > THRESHOLD:
        print(f"   🚨 ALERT: RAM usage is high at {ram}%!")

# ==========================================
# 3. DEFINE THE EXPORT FUNCTION
# ==========================================
# This handles the "Exported performance reports" bullet point
def export_report():
    cursor.execute('SELECT * FROM metrics')
    rows = cursor.fetchall()
    
    # Write the database data into a CSV file (which opens in Excel)
    with open('performance_report.csv', 'w') as file:
        file.write("ID,Timestamp,CPU%,RAM%,Disk%\n")
        for row in rows:
            file.write(f"{row[0]},{row[1]},{row[2]},{row[3]},{row[4]}\n")
    print("\n📄 Report exported to 'performance_report.csv'")

# ==========================================
# 4. THE MAIN MONITORING LOOP
# ==========================================
# This handles the "Monitored in real time" bullet point
print("Starting System Health Monitor...")
print("Press Ctrl+C to stop and generate a report.\n")

try:
    while True: # This loop runs forever until you stop it
        # Get current time
        now = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        
        # Get metrics using psutil
        cpu = psutil.cpu_percent(interval=1) # interval=1 means it measures over 1 second
        ram = psutil.virtual_memory().percent
        disk = psutil.disk_usage('/').percent # '/' is the root drive (C: on Windows)

        # Print to console (Real-time monitoring)
        print(f"[{now}] CPU: {cpu:5.1f}% | RAM: {ram:5.1f}% | Disk: {disk:5.1f}%")
        
        # Check for alerts
        check_alerts(cpu, ram)
        
        # Save to database
        cursor.execute('INSERT INTO metrics (timestamp, cpu, ram, disk) VALUES (?, ?, ?, ?)', 
                       (now, cpu, ram, disk))
        conn.commit()
        
        # Wait 3 seconds before checking again
        time.sleep(3)

except KeyboardInterrupt:
    # If you press Ctrl+C, it stops the loop and jumps here
    print("\n\nStopping monitor...")
    export_report()
    
finally:
    # Always close your database when done
    conn.close()
    print("Database connection closed. Goodbye!")