import argparse
import subprocess
from rich.console import Console
from rich.table import Table

console = Console()

def run_command(command):
    try:
        result = subprocess.run(
            command,
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="ignore",
            timeout=300
        )

        stdout = result.stdout.strip() if result.stdout else ""
        stderr = result.stderr.strip() if result.stderr else ""

        if stdout:
            return stdout

        if stderr:
            return stderr

        return "No output returned."

    except subprocess.TimeoutExpired:
        return "Error: command timed out."
    except Exception as e:
        return f"Error: {e}"

def ask_codex(question):
    return run_command([
        "codex.cmd",
        "exec",
        "--skip-git-repo-check",
        question
    ])

def ask_claude(question):
    return run_command([
        "claude",
        "-p",
        question
    ])

def main():
    parser = argparse.ArgumentParser(description="Compare Codex and Claude Code answers.")
    parser.add_argument("question", help="Question to ask both AI tools")
    args = parser.parse_args()

    console.print("[yellow]Thinking...[/yellow]")

    codex_answer = ask_codex(args.question)
    claude_answer = ask_claude(args.question)

    table = Table(title=f"Question: {args.question}")
    table.add_column("Codex", overflow="fold")
    table.add_column("Claude Code", overflow="fold")

    table.add_row(codex_answer, claude_answer)

    console.print(table)

if __name__ == "__main__":
    main()
