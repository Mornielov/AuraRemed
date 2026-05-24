```python
import sqlite3

def login_user(username, password):
    '''
    [AuraRemed Security Mitigation Report]
    - Vulnerability Detected: SQL Injection
    - Exploit Risk: An attacker could exploit this vulnerability to execute arbitrary SQL commands and potentially gain unauthorized access.
    - Remediation Applied: The function now uses parameterized queries to prevent SQL injection. This ensures that user inputs are treated as data and not executable code.
    '''
    query = "SELECT * FROM users WHERE username = ? AND password = ?"
    conn = sqlite3.connect("production.db")
    cursor = conn.cursor()
    return cursor.execute(query, (username, password)).fetchall()
```