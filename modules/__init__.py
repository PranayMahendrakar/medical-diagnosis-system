"""Base utilities for Medical Diagnosis System modules."""

import ollama
from rich.console import Console
from rich.panel import Panel
from rich.prompt import Prompt
from rich.markdown import Markdown

console = Console()

MODEL = "llama3.2"

MEDICAL_SYSTEM_PROMPT = """You are an expert medical AI assistant designed to support healthcare 
professionals in diagnostic analysis. You have extensive knowledge of:
- Clinical medicine and pathophysiology
- Laboratory diagnostics and interpretation
- Pharmacology and drug interactions
- Evidence-based treatment guidelines
- Medical terminology and anatomy

IMPORTANT GUIDELINES:
1. Always provide evidence-based information
2. Include confidence levels for diagnoses
3. Recommend appropriate follow-up tests when needed
4. Flag any red flags or emergency conditions
5. Never replace professional medical judgment
6. Cite relevant clinical guidelines when possible

Format responses clearly with sections, bullet points, and highlight critical findings."""

def chat(prompt: str, system_prompt: str = MEDICAL_SYSTEM_PROMPT) -> str:
    """Send a prompt to Ollama and return the response."""
    try:
        response = ollama.chat(
            model=MODEL,
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": prompt}
            ]
        )
        return response['message']['content']
    except Exception as e:
        return f"Error communicating with Ollama: {e}\nMake sure Ollama is running with: ollama serve"

def get_multiline_input(prompt_text: str = "Enter text (type 'END' on a new line when done):") -> str:
    """Get multiline input from user."""
    console.print(f"[dim]{prompt_text}[/dim]")
    lines = []
    while True:
        try:
            line = input()
            if line.strip().upper() == 'END':
                break
            lines.append(line)
        except EOFError:
            break
    return '\n'.join(lines)

def display_result(title: str, content: str, style: str = "green"):
    """Display formatted result in a panel."""
    console.print(Panel(Markdown(content), title=title, border_style=style))

def display_warning(message: str):
    """Display a warning message."""
    console.print(Panel(message, title="⚠️ Warning", border_style="yellow"))

def display_critical(message: str):
    """Display a critical alert."""
    console.print(Panel(message, title="🚨 CRITICAL ALERT", border_style="red bold"))
