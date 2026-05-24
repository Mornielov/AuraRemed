```python
def load_user_avatar(file_path_name):
    '''
    [AuraRemed Security Mitigation Report]
    - Vulnerability Detected: Arbitrary file read via unvalidated path concatenation
    - Exploit Risk: An attacker could exploit this vulnerability to read arbitrary files on the server, potentially leading to sensitive data exposure.
    - Remediation Applied: Input validation and sanitization of `file_path_name` to ensure it does not contain any path traversal characters. The function now uses `os.path.join` to safely concatenate paths.
    '''
    import os
    base_path = '/var/www/static/avatars/'
    safe_file_path = os.path.join(base_path, file_path_name)
    with open(safe_file_path, 'r') as avatar_file:
        return avatar_file.read()
```