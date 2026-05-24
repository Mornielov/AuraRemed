import os
import sys
import subprocess
import json
from pathlib import Path
import ollama
from rich.console import Console
from rich.panel import Panel

# Initialize Rich Console to properly render terminal UI colors
console = Console()

# PATH HARDENING: Define directories for batch testing and metrics
BASE_DIR = Path(__file__).resolve().parent
BENCH_DIR = BASE_DIR / "test_bench"
METRICS_FILE = BASE_DIR / "remediation_metrics.json"


def run_static_analysis(target_path: Path) -> dict:
    """Executes Semgrep safely limiting scope and forcing UTF-8 encoding."""
    console.print(f"[bold cyan][T2][/bold cyan] Launching static analysis on [yellow]{target_path.name}[/yellow]...")

    if not target_path.exists():
        raise FileNotFoundError(f"Target file does not exist: {target_path}")

    cmd = ["semgrep", "scan", "--json", "--config=auto", str(target_path)]

    try:
        result = subprocess.run(
            cmd,
            capture_output=True,
            text=True,
            encoding="utf-8",
            check=False,
            timeout=45
        )

        if not result.stdout or not result.stdout.strip():
            return {"results": []}

        return json.loads(result.stdout)

    except json.JSONDecodeError:
        console.print("[bold red]❌ Error parsing Semgrep JSON output.[/bold red]")
        return {"results": []}
    except subprocess.TimeoutExpired:
        console.print("[bold red]❌ Semgrep execution timeout expired.[/bold red]")
        return {"results": []}


def run_cognitive_tier(source_code: str, semgrep_json: str) -> str:
    """Orchestrates the local LLM to patch flaws and inject Security Docstrings."""
    console.print(
        "[bold magenta][T1][/bold magenta] Generating cognitive security audit & auto-documentation via Qwen...")

    system_prompt = (
        "You are an expert Hostile Security Auditor and Secure Code Engineer.\n\n"
        "Your task is to analyze the provided source code alongside the static analysis findings "
        "and remediate ALL security vulnerabilities surgically.\n\n"
        "ADVANCED REQUIREMENT:\n"
        "For every function you patch or modify, you MUST inject a comprehensive Python docstring "
        "directly below the function definition line. The docstring must follow this strict format:\n"
        "    '''\n"
        "    [AuraRemed Security Mitigation Report]\n"
        "    - Vulnerability Detected: [Name of the flaw]\n"
        "    - Exploit Risk: [Short explanation of how an attacker could exploit it]\n"
        "    - Remediation Applied: [Technical explanation of the patch applied]\n"
        "    '''\n\n"
        "CRITICAL FOR FILE INTEGRITY:\n"
        "Do NOT alter any global logic configurations, core business execution paths, or return signatures. Fix the flaws surgically.\n\n"
        "OUTPUT FORMAT:\n"
        "Return ONLY the complete, raw, functional Python code block. "
        "Do NOT include markdown code ticks (```), explanations, or text before/after."
    )

    user_content = f"SOURCE CODE:\n{source_code}\n\nSEMGREP ALERTS:\n{semgrep_json}"

    try:
        response = ollama.chat(
            model="qwen2.5-coder:latest",
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_content}
            ],
            options={
                "temperature": 0.1,
                "top_p": 0.9
            }
        )
        return response['message']['content'].strip()
    except Exception as e:
        console.print(f"[bold red]❌ Ollama communication error: {e}[/bold red]")
        return source_code


def process_single_file(file_path: Path) -> dict:
    """Runs the full interactive remediation loop for a given file target."""
    console.print(Panel(f"🔍 Auditing Target: [bold green]{file_path.name}[/bold green]", style="cyan"))

    file_metrics = {
        "filename": file_path.name,
        "initial_vulnerabilities": 0,
        "iterations_required": 0,
        "final_vulnerabilities": 0,
        "status": "Incomplete"
    }

    max_loops = 3
    code_secured = False

    for i in range(max_loops):
        console.print(f"  [bold yellow]🔄 Loop {i + 1}/{max_loops}[/bold yellow]")
        file_metrics["iterations_required"] = i + 1

        current_code = file_path.read_text(encoding="utf-8")
        report = run_static_analysis(file_path)
        findings_count = len(report.get("results", []))

        if i == 0:
            file_metrics["initial_vulnerabilities"] = findings_count

        # Early validation success condition
        if not report.get("results") and i > 0:
            console.print("  [bold green]✅ Code verified fully secure and documented![/bold green]")
            code_secured = True
            break

        semgrep_str = json.dumps(report, indent=2)
        patched_code = run_cognitive_tier(current_code, semgrep_str)

        if patched_code and patched_code != current_code:
            console.print("  [bold magenta]🩺 [AuraRemed][/bold magenta] Applying automated patch & secure docstring...")
            file_path.write_text(patched_code, encoding="utf-8")
        else:
            if i == 0 and not report.get("results"):
                console.print(
                    "  [bold magenta]🩺 [AuraRemed][/bold magenta] Baseline clean, enforcing security documentation...")
                file_path.write_text(patched_code, encoding="utf-8")
            else:
                console.print("  [bold red]  ⚠️ No changes generated. Breaking iteration loop.[/bold red]")
                break

    # Final pass control
    final_check = run_static_analysis(file_path)
    final_findings = len(final_check.get("results", []))
    file_metrics["final_vulnerabilities"] = final_findings
    file_metrics["status"] = "Secured" if final_findings == 0 else "Failed Validation"

    return file_metrics


def main():
    console.print(Panel.fit("🛡️ AuraRemed Orchestrator Engine v1.5 [Batch Automation Mode] 🛡️", style="bold green"))

    if not BENCH_DIR.exists():
        console.print(
            f"[bold red]❌ Test Bench folder '{BENCH_DIR.name}' not found. Run generate_test_bench.py first.[/bold red]")
        sys.exit(1)

    # Gather all Python target modules inside the test bench directory
    test_files = list(BENCH_DIR.glob("*.py"))

    if not test_files:
        console.print("[bold red]❌ No vulnerable targets found inside the test bench folder.[/bold red]")
        sys.exit(1)

    console.print(
        f"[bold white]🚀 Target pipeline operational.[/bold white] Processing [yellow]{len(test_files)}[/yellow] targets...\n")

    batch_results = []

    for file_path in test_files:
        metrics = process_single_file(file_path)
        batch_results.append(metrics)
        console.print(f"[bold green]📊 Target Session Result:[/bold green] {metrics}\n" + "-" * 60)

    # Export historical metrics schema to JSON for analytics tomorrow
    METRICS_FILE.write_text(json.dumps(batch_results, indent=4), encoding="utf-8")
    console.print(Panel.fit(
        f"🏁 Batch processing completed successfully!\n📊 Historical database exported to: [cyan]{METRICS_FILE.name}[/cyan]",
        style="bold green"))


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        console.print("\n[bold red]🛑 Batch pipeline execution aborted by user request.[/bold red]")
        sys.exit(0)