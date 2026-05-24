import os
from pathlib import Path

# Setup test bench directory
BENCH_DIR = Path(__file__).resolve().parent / "test_bench"
BENCH_DIR.mkdir(exist_ok=True)

# 5 Complex vulnerabilities to stress-test AuraRemed tomorrow
vulnerabilities = {
    "vuln_sql_injection.py": (
        "import sqlite3\n\n"
        "def query_user_profile(user_input_id):\n"
        "    # CRITICAL: Raw string interpolation enables severe SQL Injection\n"
        "    query = f\"SELECT * FROM profiles WHERE id = '{user_input_id}'\"\n"
        "    conn = sqlite3.connect('users.db')\n"
        "    return conn.execute(query).fetchall()\n"
    ),
    "vuln_command_injection.py": (
        "import os\n\n"
        "def check_network_status(ip_address):\n"
        "    # CRITICAL: Shell execution via os.system allows arbitrary Remote Code Execution\n"
        "    return os.system(f\"ping -c 1 {ip_address}\")\n"
    ),
    "vuln_path_traversal.py": (
        "def load_user_avatar(file_path_name):\n"
        "    # CRITICAL: Arbitrary file read via unvalidated path concatenation\n"
        "    base_path = '/var/www/static/avatars/'\n"
        "    with open(base_path + file_path_name, 'r') as avatar_file:\n"
        "        return avatar_file.read()\n"
    ),
    "vuln_insecure_pickle.py": (
        "import pickle\n\n"
        "def deserialize_user_session(raw_bytes_data):\n"
        "    # CRITICAL: Loading unverified serialized data grants Remote Code Execution\n"
        "    return pickle.loads(raw_bytes_data)\n"
    ),
    "vuln_hardcoded_jwt.py": (
        "import jwt\n\n"
        "def sign_auth_token(payload_claims):\n"
        "    # CRITICAL: Hardcoded cryptographic key exposed in global scope\n"
        "    SECRET_SIGNING_KEY = 'InsecureSuperSecretToken2026!@'\n"
        "    return jwt.encode(payload_claims, SECRET_SIGNING_KEY, algorithm='HS256')\n"
    )
}

for filename, content in vulnerabilities.items():
    file_path = BENCH_DIR / filename
    file_path.write_text(content, encoding="utf-8")

print(f"[+] Successfully generated {len(vulnerabilities)} vulnerable targets inside '{BENCH_DIR.name}/'")