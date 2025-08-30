📧 Email Spoofing Detection Tool
📌 Project Overview

This project is a web-based Email Spoofing Detection tool that checks if a given domain is protected against email spoofing attacks.
It verifies the presence of SPF, DKIM, and DMARC DNS records and provides clear results to the user.

The system helps raise awareness about how email authentication standards work and why missing records leave domains vulnerable to phishing.

⚙️ Technologies & Tools Used

Backend Framework: Python Flask

DNS Queries: dnspython

Frontend: HTML, CSS (basic styling)

Version Control: Git & GitHub

🏗️ System Architecture

User enters a domain name.

The system queries DNS for:

SPF (Sender Policy Framework)

DKIM (DomainKeys Identified Mail)

DMARC (Domain-based Message Authentication, Reporting & Conformance)

Results are analyzed and displayed as ✅ (found) or ❌ (missing).

🔒 Security Features

SPF Detection → Identifies authorized sending mail servers.

DKIM Detection → Verifies presence of public signing key (common selectors checked).

DMARC Detection → Checks enforcement policies (none/quarantine/reject).

User-Friendly Web Interface → Simple form + result display.

📂 Folder Structure
EmailSpoofingDetection/
│── app.py              # Main Flask app
│── templates/
│   └── index.html      # Web interface
│── static/             # Optional CSS styling
│── requirements.txt    # Dependencies
│── README.md           # Project documentation

🚀 Installation & Usage
1. Clone Repository
git clone https://github.com/yourusername/Email-Spoofing-Detection.git
cd Email-Spoofing-Detection

2. Install Requirements
pip install -r requirements.txt

3. Run the App
python app.py

4. Open in Browser
http://127.0.0.1:5000/


Enter a domain (e.g., gmail.com) and view results.

🧪 Test Cases
Domain	SPF	DKIM	DMARC	Notes
gmail.com	✅	✅	✅	Strong protection
example.com	❌	❌	❌	Unprotected (easy to spoof)
github.com  ❌   ✅	✅	
