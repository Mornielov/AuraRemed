```text
 █████╗ ██╗   ██╗██████╗  █████╗ ██████╗ ███████╗███╗   ███╗███████╗██████╗ 
██╔══██╗██║   ██║██╔══██╗██╔══██╗██╔══██╗██╔════╝████╗ ████║██╔════╝██╔══██╗
███████║██║   ██║██████╔╝███████║██████╔╝█████╗  ██╔████╔██║█████╗  ██║  ██║
██╔══██║██║   ██║██╔══██╗██╔══██║██╔══██╗██╔══╝  ██║╚██╔╝██║██╔══╝  ██║  ██║
██║  ██║╚██████╔╝██║  ██║██║  ██║██║  ██║███████╗██║ ╚═╝ ██║███████╗██████╔╝
╚═╝  ╚═╝ ╚═════╝ ╚═╝  ╚═╝╚═╝  ╚═╝╚═╝  ╚═╝╚══════╝╚═╝     ╚═╝╚══════╝╚═════╝ 
               >> AuraRemed: AI Red Teaming & Auto-Remediation <<
🛠️ Two-Tier Hybrid Architecture
AuraRemed breaks the limitations of traditional, rigid security scripts by combining deterministic precision with AI heuristic reasoning:

Tier 2 (Deterministic Static Analysis): Runs an automated scan using Semgrep to catch known flaws, injections, or bad practices based on industry-standard patterns.

Tier 1 (Cognitive Remediation): The engine orchestrates a secure interaction with a local LLM (qwen2.5-coder) to perform deep context analysis and generate surgical patches for the identified vulnerabilities.

🔄 The Autonomous Auto-Remediation Loop
Unlike common code assistants that only suggest text, AuraRemed operates in a real, interactive deployment loop of up to 3 automatic iterations:

Plaintext
[Original Code]
       ↓
[Semgrep Static Scan] ──> Any security risks? ── (No) ──> [Success: Exit 0]
       ↓ (Yes)
[Qwen Cognitive Remediation]
       ↓
[Hot-Swapping & Injection]
       ↓
[Full Re-scan Validation] ──> Loop back to evaluate operational status
If the model introduces a syntax error, bad formatting, or a secondary security warning during remediation, the static analyzer catches it in the next round, forcing the LLM to self-correct based on the failure history. The process features a physical Safety Cap (max 3 loops) to prevent infinite execution loops.

🧬 Advanced Feature: Sandbox Mirror Self-Patching PoC
The repository implements an advanced Sandbox Mirroring & Self-Remediation Proof of Concept (code03.py). This layout mimics how AuraRemed treats high-criticality environments before touching production:

Isolated Sandbox Cloning: Instead of modifying the live runtime blindly, the architecture establishes code03.py as an exact sandbox mirror.

Context-Aware In-Memory Mutation: The local LLM receives the orchestrator’s whole internal structure alongside the static analysis findings. It targets hardcoded simulation secrets and performs an in-memory rewrite, hardening security definitions (e.g., migrating plain credentials to secure environment variable setups like os.environ.get).

Structural Integrity Shield: The prompt forces the cognitive tier to strictly respect and maintain the core runtime engine loops, imports, and interface layers, showing that advanced AI can safely repair critical backend orchestrators without breaking operational stability.

🚀 Requirements & Installation
System Dependencies
Python 3.10 or higher (Fully verified on Windows and Linux local environments).

Ollama running in the background with qwen2.5-coder:latest.

Clone & Configure
Bash
# Pull the code-optimized local model
ollama run qwen2.5-coder:latest

# Install framework pipeline dependencies
pip install semgrep ollama rich
Run the Main Engine
Bash
python main.py

## 📊 Performance Analytics & Benchmark Results

Below is the live empirical analytics report generated during system stress-testing over 5 complex security vulnerability matrices (SQLi, Path Traversal, RCE, Insecure Deserialization, and Cryptographic Key Exposures):

![AuraRemed Performance Analytics](auraremed_performance.png)