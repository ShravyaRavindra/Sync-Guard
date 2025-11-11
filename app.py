# app.py (Final Version with Reports & Settings)
from flask import Flask, render_template, jsonify, request, Response
import sqlite3
from datetime import datetime
import random
import smtplib
from email.message import EmailMessage
import io
import csv

# --- Basic Flask App Setup ---
app = Flask(__name__)

# --- 📧 CONFIGURATION for Email Alerts ---
SENDER_EMAIL = "your_email@gmail.com"
SENDER_PASSWORD = "your_google_app_password"
RECIPIENT_EMAIL = "recipient_email@example.com"


# --- Database Functions ---
def log_event(event_type, details):
    conn = sqlite3.connect('syncguard.db', check_same_thread=False)
    cursor = conn.cursor()
    cursor.execute("INSERT INTO audit_log (event_type, details) VALUES (?, ?)", (event_type, details))
    conn.commit()
    conn.close()

# --- SIMULATED Network Automation Functions ---
def run_router_commands(commands):
    print("\n--- SIMULATING ROUTER COMMANDS ---")
    for command in commands:
        print(f"  > {command}")
    print("------------------------------------")

def apply_acl_to_router():
    commands = ["configure terminal", "ip access-list extended RESTRICT_JUNIOR", "deny tcp any any eq 22", "end"]
    run_router_commands(commands)
    log_event("ACL_APPLIED", "Access restricted for junior_tech role.")

def remove_acl_from_router():
    commands = ["configure terminal", "no ip access-list extended RESTRICT_JUNIOR", "end"]
    run_router_commands(commands)
    log_event("ACL_REMOVED", "Access opened for junior_tech role.")

# --- Feature Implementations ---
def get_ntp_sync_status():
    simulated_offset_ms = round(random.uniform(-15.0, 15.0), 2)
    log_event("NTP_CHECK", f"Simulated sync complete. Offset: {simulated_offset_ms} ms")
    return f"{simulated_offset_ms} ms"

def scan_network():
    known_devices = ['192.168.1.1 (Router)', '192.168.1.10 (NTP Server)']
    log_event("NETWORK_SCAN", f"Scan complete. Found {len(known_devices)} devices.")
    return known_devices

def backup_router_config():
    timestamp = datetime.now().strftime('%Y-%m-%d_%H-%M-%S')
    simulated_config = f"! Router Config Backup\n! Timestamp: {timestamp}\nhostname Router0\n!"
    filename = f"router-backup-{timestamp}.txt"
    with open(filename, 'w') as f:
        f.write(simulated_config)
    log_event("CONFIG_BACKUP", f"Configuration saved to {filename}")
    return {"status": "success", "filename": filename}

def send_alert_email(subject, body):
    if not SENDER_EMAIL or not SENDER_PASSWORD or SENDER_EMAIL == "your_email@gmail.com":
        print("Email credentials not set. Skipping email alert.")
        return
    try:
        msg = EmailMessage()
        msg.set_content(body)
        msg['Subject'] = subject
        msg['From'] = SENDER_EMAIL
        msg['To'] = RECIPIENT_EMAIL
        server = smtplib.SMTP_SSL('smtp.gmail.com', 465)
        server.login(SENDER_EMAIL, SENDER_PASSWORD)
        server.send_message(msg)
        server.quit()
        log_event("EMAIL_ALERT", f"Alert sent to {RECIPIENT_EMAIL}: {subject}")
        print(f"Email alert sent: {subject}")
    except Exception as e:
        print(f"Failed to send email: {e}")

def check_time_policy():
    now = datetime.now()
    current_time = now.strftime("%H:%M")
    is_weekday = 0 <= now.weekday() < 5
    conn = sqlite3.connect('syncguard.db', check_same_thread=False)
    policy = conn.cursor().execute("SELECT start_time, end_time, weekdays_only FROM policies WHERE role = 'junior_tech'").fetchone()
    conn.close()
    if policy:
        start_time, end_time, weekdays_only = policy
        is_in_time_window = start_time <= current_time < end_time
        if (weekdays_only and not is_weekday) or not is_in_time_window:
            apply_acl_to_router()
        else:
            remove_acl_from_router()

# --- Flask Web Routes ---
@app.route('/')
def dashboard():
    return render_template('index.html')

@app.route('/api/data')
def get_data():
    conn = sqlite3.connect('syncguard.db', check_same_thread=False)
    logs = conn.cursor().execute("SELECT timestamp, event_type, details FROM audit_log ORDER BY timestamp DESC LIMIT 20").fetchall()
    conn.close()
    status = {'ntp_server': '192.168.1.10', 'router_status': "Reachable", 'clock_offset': get_ntp_sync_status()}
    return jsonify(logs=logs, status=status)

@app.route('/backup', methods=['POST'])
def handle_backup():
    return jsonify(backup_router_config())

@app.route('/scan')
def handle_scan():
    return jsonify(devices=scan_network())

# --- NEW: Routes for Reports and Settings ---
@app.route('/api/all_logs')
def get_all_logs():
    """Fetches all logs for the reports page."""
    conn = sqlite3.connect('syncguard.db', check_same_thread=False)
    logs = conn.cursor().execute("SELECT timestamp, event_type, details FROM audit_log ORDER BY timestamp DESC").fetchall()
    conn.close()
    return jsonify(logs=logs)

@app.route('/download/logs')
def download_logs():
    """Generates and downloads a CSV of all logs."""
    conn = sqlite3.connect('syncguard.db', check_same_thread=False)
    logs = conn.cursor().execute("SELECT timestamp, event_type, details FROM audit_log ORDER BY timestamp ASC").fetchall()
    conn.close()
    
    output = io.StringIO()
    writer = csv.writer(output)
    writer.writerow(['Timestamp', 'EventType', 'Details']) # Header
    for row in logs:
        writer.writerow(row)
    
    output.seek(0)
    return Response(output, mimetype="text/csv", headers={"Content-Disposition":"attachment;filename=audit_log.csv"})

@app.route('/api/policies')
def get_policies():
    """Fetches all policies for the settings page."""
    conn = sqlite3.connect('syncguard.db', check_same_thread=False)
    policies = conn.cursor().execute("SELECT role, start_time, end_time, weekdays_only FROM policies").fetchall()
    conn.close()
    return jsonify(policies=policies)

@app.route('/api/policy/update', methods=['POST'])
def update_policy():
    """Updates a policy in the database."""
    data = request.get_json()
    conn = sqlite3.connect('syncguard.db', check_same_thread=False)
    conn.cursor().execute("UPDATE policies SET start_time = ?, end_time = ?, weekdays_only = ? WHERE role = ?", 
                          (data['start_time'], data['end_time'], data['weekdays_only'], data['role']))
    conn.commit()
    conn.close()
    log_event("POLICY_UPDATE", f"Policy for role '{data['role']}' updated.")
    check_time_policy() # Run the check again to immediately apply the new policy
    return jsonify(status="success", message="Policy updated successfully.")

# --- Main Execution ---
if __name__ == '__main__':
    check_time_policy()
    app.run(debug=True, use_reloader=False)