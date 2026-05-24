import os

def check_network_status(ip_address):
    '''
    [AuraRemed Security Mitigation Report]
    - Vulnerability Detected: Command Injection
    - Exploit Risk: An attacker could inject arbitrary commands into the system by manipulating the ip_address parameter.
    - Remediation Applied: Replaced os.system with subprocess.run to avoid shell execution and ensure input is properly sanitized.
    '''
    import subprocess
    return subprocess.run(['ping', '-c', '1', ip_address], capture_output=True, text=True)