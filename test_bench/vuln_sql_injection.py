```python
import sqlite3

def query_user_profile(user_input_id):
    '''
    [AuraRemed Security Mitigation Report]
    - Vulnerability Detected: SQL Injection
    - Exploit Risk: An attacker could exploit this vulnerability to execute arbitrary SQL commands, potentially leading to data theft or manipulation.
    - Remediation Applied: Replaced raw string interpolation with parameterized queries to prevent SQL injection attacks.
    '''
    query = "SELECT * FROM profiles WHERE id = ?"
    conn = sqlite3.connect('users.db')
    cursor = conn.cursor()
    cursor.execute(query, (user_input_id,))
    return cursor.fetchall()
```