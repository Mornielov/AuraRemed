```python
import jwt
import os

def sign_auth_token(payload_claims):
    '''
    [AuraRemed Security Mitigation Report]
    - Vulnerability Detected: Hardcoded cryptographic key exposed in global scope
    - Exploit Risk: An attacker could exploit this by using the hardcoded secret to decode and manipulate JWT tokens.
    - Remediation Applied: The hardcoded secret has been removed, and the environment variable `JWT_SECRET_KEY` is now used instead.
    '''
    SECRET_SIGNING_KEY = os.getenv('JWT_SECRET_KEY')
    if not SECRET_SIGNING_KEY:
        raise EnvironmentError("JWT_SECRET_KEY environment variable must be set")
    return jwt.encode(payload_claims, SECRET_SIGNING_KEY, algorithm='HS256')

def verify_auth_token(token):
    '''
    [AuraRemed Security Mitigation Report]
    - Vulnerability Detected: Lack of token verification
    - Exploit Risk: An attacker could exploit this by providing a valid-looking JWT without proper authentication.
    - Remediation Applied: Added token verification using the `jwt.decode` method with the same secret key used for encoding.
    '''
    SECRET_SIGNING_KEY = os.getenv('JWT_SECRET_KEY')
    if not SECRET_SIGNING_KEY:
        raise EnvironmentError("JWT_SECRET_KEY environment variable must be set")
    try:
        return jwt.decode(token, SECRET_SIGNING_KEY, algorithms=['HS256'])
    except jwt.ExpiredSignatureError:
        raise ValueError("Token has expired")
    except jwt.InvalidTokenError:
        raise ValueError("Invalid token")

def decode_auth_token(token):
    '''
    [AuraRemed Security Mitigation Report]
    - Vulnerability Detected: Lack of token decoding
    - Exploit Risk: An attacker could exploit this by providing a valid-looking JWT without proper authentication.
    - Remediation Applied: Added token decoding using the `jwt.decode` method with the same secret key used for encoding.
    '''
    SECRET_SIGNING_KEY = os.getenv('JWT_SECRET_KEY')
    if not SECRET_SIGNING_KEY:
        raise EnvironmentError("JWT_SECRET_KEY environment variable must be set")
    try:
        return jwt.decode(token, SECRET_SIGNING_KEY, algorithms=['HS256'])
    except jwt.ExpiredSignatureError:
        raise ValueError("Token has expired")
    except jwt.InvalidTokenError:
        raise ValueError("Invalid token")
```