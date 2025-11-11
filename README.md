🛡️ Sync-Guard: A Secure Network Automation & Auditing Dashboard
Sync-Guard is a full-stack Python application that simulates a professional Network Operations Center (NOC) tool. It provides a secure, web-based dashboard to manage, monitor, and audit a simulated enterprise network, featuring time-gated access control, live reporting, and automated alerts.
🚀 Key Features
⏳ Time-Gated Access Control: Automatically simulates the application and removal of router ACLs (firewall rules) based on time-of-day policies stored in a database.

🖥️ Interactive Web Dashboard: A multi-page web application built with Flask that provides a central control panel for the entire system.

📈 Live Audit Log: A dynamic Plotly graph visualizes all network and security events in real-time, with different markers for event types (e.g., ACL applied, backup, network scan).

📂 Multi-Page Interface: A clean sidebar navigates between a live Dashboard, a historical Reports page, and a functional Settings page.

📧 Automated Email Alerting: Automatically sends email alerts (via Gmail) when critical security events occur, such as the application of a restrictive policy.

🛠️ Administrative Tools:

💾 Configuration Backup: One-click button to (simulate) backing up a router's configuration to a timestamped file.

📡 Network Discovery: Scans the (simulated) network to discover and list all active devices.

📄 Report Generation: The Reports page displays a complete, searchable table of all historical audit logs and allows for downloading the entire log as a CSV file.

⚙️ Dynamic Policy Management: The Settings page allows an administrator to view and update the access control policies (e.g., change the allowed start/end times) directly from the web interface.

🛠️ Tech Stack
Backend: Python

Web Framework: Flask

Database: SQLite3

Email: smtplib & email.message

Frontend: HTML5, CSS3, JavaScript

Visualization: Plotly.js

UI: Font Awesome (for icons) & Google Fonts

Design & Prototyping: Cisco Packet Tracer
📖 Project Story & Design
This project was initially designed and prototyped as a hybrid application intended to connect directly to a live network built in Cisco Packet Tracer. The goal was for the Python script to use the Network Controller's REST API to manage the virtual hardware.

Due to local machine and firewall configuration challenges, the project was pivoted to a full-simulation model. The Packet Tracer network serves as the design blueprint and defines the rules, IPs, and logic. The final Python application is a self-contained tool that perfectly simulates all network automation and monitoring tasks, making it fully portable and functional without any complex network setup.

🏃 How to Run
This project is 100% self-contained and does not require Cisco Packet Tracer to run.

1. Prerequisites
Python 3.x

(Optional) A Gmail account with a generated "App Password" for the email alert feature.

2. Setup
Clone or download this repository.

Open a command prompt in the project folder (SyncGuard_Project).

Create and activate a virtual environment:

Bash

python -m venv venv
venv\Scripts\activate
Install the required libraries:

Bash

pip install Flask plotly
(Optional) Configure Email: Open app.py and fill in your SENDER_EMAIL, SENDER_PASSWORD (your 16-character App Password), and RECIPIENT_EMAIL.

3. Run the Application
Initialize the Database (Run Once):

Bash

python database_setup.py
Start the Main Application:

Bash

python app.py
View the Dashboard: Open your web browser and go to http://127.0.0.1:5000.

The dashboard will be live, and all features will be functional.
