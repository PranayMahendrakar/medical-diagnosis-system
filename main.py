#!/usr/bin/env python3
"""
Multimodal Medical Diagnosis System
====================================
An AI-powered comprehensive diagnostic assistant that processes patient history,
symptoms, lab results, and provides differential diagnosis using Llama.

Author: Pranay M.
"""

import sys
from rich.console import Console
from rich.panel import Panel
from rich.table import Table
from rich.prompt import Prompt, IntPrompt, Confirm
from rich.markdown import Markdown
from datetime import datetime

console = Console()

MODULES = {
    1: ("Patient History Analyzer", "modules.patient_history"),
    2: ("Symptom Assessment Engine", "modules.symptom_assessment"),
    3: ("Lab Results Interpreter", "modules.lab_interpreter"),
    4: ("Differential Diagnosis Generator", "modules.differential_diagnosis"),
    5: ("Treatment Recommendation System", "modules.treatment_recommender"),
    6: ("Drug Interaction Checker", "modules.drug_interactions"),
    7: ("Risk Assessment Calculator", "modules.risk_assessment"),
    8: ("Medical Report Generator", "modules.report_generator"),
    9: ("Clinical Decision Support", "modules.clinical_decision"),
    10: ("Patient Education Content", "modules.patient_education"),
}

def show_banner():
    banner = """
╔═══════════════════════════════════════════════════════════════════╗
║     🏥 MULTIMODAL MEDICAL DIAGNOSIS SYSTEM                        ║
║     Powered by Llama AI                                           ║
║     Author: Pranay M.                                             ║
╚═══════════════════════════════════════════════════════════════════╝
    """
    console.print(Panel(banner, style="bold blue"))

def show_menu():
    table = Table(title="📋 Available Diagnostic Modules", show_header=True)
    table.add_column("#", style="cyan", width=4)
    table.add_column("Module", style="green")
    table.add_column("Description", style="yellow")
    
    descriptions = [
        "Analyze comprehensive patient medical history",
        "Assess and categorize patient symptoms",
        "Interpret laboratory test results",
        "Generate differential diagnoses with probabilities",
        "Recommend evidence-based treatments",
        "Check for potential drug interactions",
        "Calculate disease and complication risks",
        "Generate comprehensive medical reports",
        "AI-assisted clinical decision support",
        "Create patient education materials",
    ]
    
    for i, (name, _) in MODULES.items():
        table.add_row(str(i), name, descriptions[i-1])
    
    console.print(table)
    console.print("\n[dim]Enter 0 to exit[/dim]")

def main():
    show_banner()
    
    console.print("[yellow]⚠️  DISCLAIMER: This system is for educational purposes only.[/yellow]")
    console.print("[yellow]   Always consult qualified healthcare professionals for medical decisions.[/yellow]\n")
    
    while True:
        show_menu()
        
        try:
            choice = IntPrompt.ask("\n[bold cyan]Select module[/bold cyan]", default=0)
            
            if choice == 0:
                console.print("\n[green]Thank you for using Medical Diagnosis System![/green]")
                break
            
            if choice in MODULES:
                module_name, module_path = MODULES[choice]
                console.print(f"\n[bold green]Loading {module_name}...[/bold green]\n")
                
                try:
                    module = __import__(module_path, fromlist=['run'])
                    module.run()
                except ImportError as e:
                    console.print(f"[red]Module error: {e}[/red]")
                except Exception as e:
                    console.print(f"[red]Error: {e}[/red]")
            else:
                console.print("[red]Invalid selection. Please try again.[/red]")
                
        except KeyboardInterrupt:
            console.print("\n[yellow]Operation cancelled.[/yellow]")
            break

if __name__ == "__main__":
    main()
