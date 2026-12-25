🔐 File Integrity Monitoring System

A Python-based cybersecurity tool that monitors file integrity using SHA-256 cryptographic hashing. It detects unauthorized file modifications, newly created files, and deleted files by comparing current file hashes against a trusted baseline.

📌 Project Overview

File Integrity Monitoring (FIM) is an important cybersecurity technique used to identify unexpected changes in files.

This project provides a simple implementation of FIM using Python. It generates SHA-256 hashes for files and stores them as a baseline. During subsequent scans, it compares the current hashes with the saved baseline to identify changes.

🎯 Objectives

Understand file integrity monitoring.

Implement SHA-256 cryptographic hashing.

Detect modified files.

Identify newly created files.

Detect deleted files.

Understand baseline-based security monitoring.

✨ Key Features

SHA-256 Hashing: Generates unique cryptographic fingerprints for files.

File Modification Detection: Identifies changes in file contents.

New File Detection: Detects files added after baseline creation.

File Deletion Detection: Identifies missing files.

Integrity Verification: Recognizes files whose contents remain unchanged.

Baseline Storage: Saves original hashes in JSON format.

🛠️ Technologies Used

Technology

Purpose

Python

Main programming language

hashlib

SHA-256 hashing

os

File and directory operations

json

Baseline storage

📂 Project Structure

File-Integrity-Monitor/
│
├── integrity\_monitor.py
├── README.md
├── hashes.json
│
└── monitored\_files/
└── sample.txt

Note: hashes.json is generated automatically when a baseline is created.

⚙️ Installation and Execution

Requirements

Python 3.x

Windows, Linux, or macOS

Steps

Clone or download this repository.

Open the project directory.

Run the following command:

python integrity\_monitor.py

Select option 1 to create the initial baseline.

Add, modify, or delete files inside the monitored\_files directory.

Select option 2 to perform an integrity scan.

📊 Detection Capabilities

Test Scenario

Expected Result

Modify an existing file

MODIFIED

Add a new file

NEW FILE

Delete an existing file

DELETED

Keep a file unchanged

UNCHANGED

🧠 Learning Outcomes

Through this project, I gained practical knowledge of cryptographic hashing, SHA-256, file handling, baseline comparison, and file integrity monitoring. I also understood how these concepts contribute to security monitoring and threat detection in cybersecurity environments.

🔒 Cybersecurity Relevance

File Integrity Monitoring helps security teams identify unexpected changes to important files. It can support the detection of unauthorized modifications, suspicious file activity, and potential security incidents.

⚠️ Limitations

This is a beginner-level educational implementation.

The baseline is stored locally and is not protected against tampering.

The program monitors files directly inside the configured folder, not nested subfolders.

It is not a replacement for an enterprise-grade FIM solution.

👨‍💻 Author

Developed as a beginner cybersecurity project to explore Python programming and file integrity monitoring.

📜 Disclaimer

This project is intended for educational and cybersecurity learning purposes only.



📸 Project Screenshots



1\. Main Menu

!\[Main Menu](Screenshots/menu.png)



2\. File Modification Detection \& Result

!\[Modification Detection](Screenshots/Detection and result.png)





