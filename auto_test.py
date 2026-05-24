import os
from ollama import Client
from rich.console import Console

console = Console()
client = Client(host='http://localhost:11434')
MODEL_NAME = 'qwen2.5-coder:latest'


# =====================================================================
# 🔥 ZONE A REPARAR (AuraRemed solo modificará lo que esté aquí dentro)
# =====================================================================
# === REMEDIATION ZONE START ===
def connect_to_database():
    # Vulnerabilidad: Credenciales expuestas en el código fuente
    db_user = "admin"
    db_pass = "SuperSecretPassword2026!"
    print(f"Conectando a la base de datos con el usuario: {db_user}")
    return f"Conexión establecida con {db_pass}"


# === REMEDIATION ZONE END ===
# =====================================================================


def self_patch():
    console.print("[bold yellow]🔄 AuraRemed iniciando auto-parcheo de su propio archivo...[/bold yellow]")

    script_path = __file__  # Descubre dinámicamente su propio nombre de archivo

    with open(script_path, 'r', encoding='utf-8') as f:
        full_code = f.read()

    # Extraemos quirúrgicamente solo la zona vulnerable usando Regex
    import re
    zone_pattern = r"(# === REMEDIATION ZONE START ===)(.*?)(# === REMEDIATION ZONE END ===)"
    match = re.search(zone_pattern, full_code, re.DOTALL)

    if not match:
        console.print("[bold red]❌ No se encontraron las marcas de la zona de remediación.[/bold red]")
        return

    vulnerable_zone = match.group(2).strip()

    # Prompt estricto para que Qwen no intente romper el resto del script
    prompt = (
        f"Eres un Ingeniero de Seguridad. Debes corregir las vulnerabilidades de esta función de Python.\n"
        f"Código vulnerable:\n{vulnerable_zone}\n\n"
        f"Instrucciones:\n"
        f"1. Corrige el hardcodeo de credenciales usando os.environ.get().\n"
        f"2. Devuelve ÚNICAMENTE el código corregido de la función.\n"
        f"3. NO incluyas explicaciones, ni bloques de markdown (```), ni alteres el nombre de la función."
    )

    console.print("🧠 Solicitando parche seguro a Qwen...")
    response = client.chat(model=MODEL_NAME, messages=[{'role': 'user', 'content': prompt}])
    patched_function = response['message']['content'].strip()

    # Reconstruimos el archivo original sustituyendo solo la zona del medio
    new_zone_content = f"\n{patched_function}\n"
    new_full_code = full_code.replace(match.group(2), new_zone_content)

    # Creamos una copia parcheada para no romper el script que está corriendo en vivo
    patched_script_path = script_path.replace(".py", "_self_patched.py")
    with open(patched_script_path, 'w', encoding='utf-8') as f:
        f.write(new_full_code)

    console.print(
        f"[bold green]✨ ¡Auto-parcheo completado con éxito! Copia segura generada en: {patched_script_path}[/bold green]")


if __name__ == "__main__":
    self_patch()