# 🛡️ SQLGuard — SQL Injection Detection & Prevention Lab


## 📌 Project Overview

SQLGuard is an advanced cybersecurity project built using **Python and SQLite** that demonstrates how SQL Injection attacks work and how defenders prevent them.

This project simulates a real-world authentication security scenario by creating:

- An intentionally vulnerable login system to demonstrate SQL Injection attacks
- A secure login system using parameterized queries
- A SQL Injection detection engine
- Security event logging for investigation


The purpose of this project is to understand SQL Injection from both perspectives:

**Attacker Perspective → How vulnerabilities are exploited**

**Defender Perspective → How attacks are detected and prevented**



---

# 🎯 Cybersecurity Skills Demonstrated

- SQL Injection Detection
- Web Application Security
- Database Security
- Secure Coding Practices
- Input Validation
- Threat Detection
- Security Logging
- SOC Analyst Investigation Workflow



---

# ⚔️ What is SQL Injection?


SQL Injection is a web application attack where an attacker manipulates user input to modify the SQL query executed by the database.


A vulnerable application may directly insert user input into SQL commands.


Example malicious input:

```
admin' OR 1=1 --
```


The application may create a query like:


```sql
SELECT *

FROM users

WHERE username='admin' OR 1=1 --'

AND password='anything';
```


The attacker changes the logic of the SQL query.

This can allow unauthorized access or authentication bypass.



---

# 🔴 Vulnerable Login System


The vulnerable module demonstrates an insecure coding practice.


User input is directly added into the SQL query:


```python
query = f"""

SELECT *

FROM users

WHERE username='{username}'

AND password='{password}'

"""
```


Problem:

The database cannot understand the difference between:

- Normal user data
- SQL commands


This allows SQL Injection attacks.



---

# 🟢 Secure Login System


The secure module prevents SQL Injection using:

## Parameterized Queries


Example:


```sql
SELECT *

FROM users

WHERE username=?

AND password=?
```


The database treats user input as data only.

The SQL structure cannot be changed by the attacker.


This prevents query manipulation.



---

# 🚀 Features


✅ SQL Injection attack simulation

✅ Secure authentication system

✅ SQL payload detection engine

✅ HIGH / LOW risk classification

✅ Security event logging

✅ SQLite database

✅ Modular Python structure

✅ Command Line Interface

✅ Error handling



---

# 📂 Project Structure


```
SQLGuard-SOC-Tool

│

├── main.py

├── requirements.txt

├── README.md

│

├── database

│   ├── setup_database.py

│   └── users.db

│

├── modules

│   ├── vulnerable.py

│   ├── secure.py

│   ├── detector.py

│   └── logger.py

│

└── logs

    └── security.log

```



---

# ⚙️ Installation


## 1. Install Required Libraries


Run:


```bash
pip install -r requirements.txt
```



---

# 🗄️ Database Setup


Create the SQLite database:


```bash
python database/setup_database.py
```


Expected output:


```
[+] Database created successfully

[+] Sample users inserted
```



---

# ▶️ Running The Project


Start the SQLGuard tool:


```bash
python main.py
```



You will see:


```
================================

        SQLGuard SOC Tool

 SQL Injection Detection Lab

================================


1. Test Vulnerable Login

2. Test Secure Login

3. Exit
```



---

# 🧪 Testing SQL Injection Attack



## Vulnerable Version


Select:

```
1
```


Enter:


```
Username:

admin' OR 1=1 --


Password:

anything
```



Result:


```
Login Successful
```


The attacker successfully bypasses authentication because the SQL query was modified.



---

# 🔐 Secure Version


Select:


```
2
```


Enter the same attack:


```
admin' OR 1=1 --
```


Result:


```
Attack Blocked
```


The input is treated as normal text and cannot change the SQL query.



---

# 🔎 Detection Engine


SQLGuard checks user input for suspicious SQL patterns:

Examples:

```
'

--

OR 1=1

UNION

SELECT
```


If detected:


```
HIGH Risk
```


Normal input:


```
LOW Risk
```



---

# 📝 Security Logging


All detected events are stored in:


```
logs/security.log
```


Example:


```
2026-06-29 INFO SQL Injection attempt detected
```



Logs provide evidence for investigation, similar to what SOC analysts review.



---

# 🧠 How The System Works


```
User Input

      ↓

SQL Injection Detector

      ↓

Risk Classification

      ↓

Authentication Test

      ↓

Security Log Creation

```



---

# 👨‍💻 SOC Analyst Relevance


This project demonstrates a basic SOC workflow:


1. Understand attacker techniques

2. Detect suspicious behavior

3. Analyze security events

4. Apply defensive controls

5. Maintain investigation logs



A SOC analyst needs knowledge of both attack methods and prevention techniques.



---

# 💼 Interview Explanation (2 Minutes)


"I built SQLGuard to understand SQL Injection from both offensive and defensive perspectives.

First, I created a vulnerable login system where user input was directly placed into SQL queries to demonstrate how attackers can manipulate database commands.

Then I created a secure version using parameterized queries, which prevents SQL Injection by separating user data from SQL instructions.

I also added a detection engine and logging system because SOC analysts need visibility into attack attempts and evidence during investigations."



---

# 🛠️ Technologies Used


- Python
- SQLite
- SQL
- Regular Expressions
- Colorama
- Python Logging Module



---

# 👤 Author

BSc IT Student
Cybersecurity / SOC Analyst Portfolio Project