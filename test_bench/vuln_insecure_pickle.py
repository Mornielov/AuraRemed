import json

def deserialize_user_session(raw_bytes_data):
    '''
    [AuraRemed Security Mitigation Report]
    - Vulnerability Detected: Insecure Deserialization
    - Exploit Risk: The use of `pickle` allows for the execution of arbitrary code if the serialized data is malicious.
    - Remediation Applied: Replaced `pickle.loads` with `json.loads`, which deserializes JSON formatted strings safely and does not execute arbitrary code.
    '''
    return json.loads(raw_bytes_data)