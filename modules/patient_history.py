"""Module 1: Patient History Analyzer - Comprehensive medical history analysis."""

from . import console, chat, get_multiline_input, display_result, Prompt

SYSTEM_PROMPT = """You are a medical history analysis expert. Analyze patient histories to:
1. Identify key medical conditions and their timeline
2. Recognize family history patterns and genetic risks
3. Evaluate lifestyle factors affecting health
4. Identify gaps in medical history that need clarification
5. Summarize pertinent positives and negatives

Structure analysis with: Demographics, Chief Complaint, History of Present Illness,
Past Medical History, Family History, Social History, Review of Systems."""

def run():
    console.print("[bold cyan]📋 Patient History Analyzer[/bold cyan]")
    console.print("[dim]Comprehensive analysis of patient medical history[/dim]\n")
    
    mode = Prompt.ask(
        "[green]Analysis mode[/green]",
        choices=["full-history", "focused", "timeline", "risk-factors"],
        default="full-history"
    )
    
    if mode == "full-history":
        console.print("\n[yellow]Enter complete patient history:[/yellow]")
        history = get_multiline_input()
        
        prompt = f"""Analyze this patient history comprehensively:

{history}

Provide:
1. 📊 DEMOGRAPHIC SUMMARY
   - Age, sex, relevant demographics

2. 🎯 CHIEF COMPLAINT ANALYSIS
   - Primary concern interpretation
   - Duration and characteristics

3. 📜 PAST MEDICAL HISTORY
   - Chronic conditions
   - Previous surgeries/procedures
   - Hospitalizations

4. 👨‍👩‍👧‍👦 FAMILY HISTORY ASSESSMENT
   - Hereditary risk patterns
   - Relevant family conditions

5. 🏃 SOCIAL HISTORY EVALUATION
   - Lifestyle factors
   - Occupational exposures
   - Risk behaviors

6. ⚠️ RED FLAGS IDENTIFIED
   - Critical findings requiring attention

7. ❓ INFORMATION GAPS
   - Missing data to request

8. 📋 SUMMARY FOR DIFFERENTIAL
   - Key points for diagnosis"""

    elif mode == "focused":
        focus_area = Prompt.ask("[green]Focus area[/green]",
                               choices=["cardiac", "respiratory", "neurological", "gi", "endocrine", "oncology"],
                               default="cardiac")
        console.print(f"\n[yellow]Enter {focus_area} focused history:[/yellow]")
        history = get_multiline_input()
        
        prompt = f"""Perform focused {focus_area} history analysis:

{history}

Analyze:
1. 🔍 SYSTEM-SPECIFIC FINDINGS
   - Relevant symptoms and signs
   - Temporal patterns

2. ⚡ RISK FACTORS
   - Specific to {focus_area} conditions
   - Modifiable vs non-modifiable

3. 🔗 RELATED SYSTEMS
   - Associated organ systems
   - Comorbidity interactions

4. 📊 SEVERITY ASSESSMENT
   - Functional impact
   - Disease burden indicators

5. 🎯 DIFFERENTIAL CONSIDERATIONS
   - Most likely {focus_area} conditions"""

    elif mode == "timeline":
        console.print("\n[yellow]Enter medical events chronologically:[/yellow]")
        history = get_multiline_input()
        
        prompt = f"""Create a medical timeline analysis:

{history}

Generate:
1. 📅 CHRONOLOGICAL TIMELINE
   - Events in temporal order
   - Duration between events

2. 🔄 DISEASE PROGRESSION
   - Pattern identification
   - Acceleration or remission periods

3. 💊 TREATMENT TIMELINE
   - Interventions and responses
   - Medication changes

4. 🔗 CAUSAL RELATIONSHIPS
   - Potential event connections
   - Cascade effects

5. 📈 TRAJECTORY ASSESSMENT
   - Current disease trajectory
   - Predicted course"""

    else:  # risk-factors
        console.print("\n[yellow]Enter patient information for risk assessment:[/yellow]")
        history = get_multiline_input()
        
        prompt = f"""Analyze risk factors from this history:

{history}

Assess:
1. 🫀 CARDIOVASCULAR RISKS
   - Framingham/ASCVD considerations
   - Modifiable factors

2. 🦠 CANCER RISKS
   - Family history patterns
   - Environmental exposures

3. 🧠 NEUROLOGICAL RISKS
   - Dementia/stroke risks
   - Cognitive factors

4. 🦴 METABOLIC RISKS
   - Diabetes risk
   - Metabolic syndrome components

5. 📊 RISK STRATIFICATION
   - High/medium/low risk categories
   - Priority interventions"""

    console.print("\n[yellow]Analyzing patient history...[/yellow]\n")
    result = chat(prompt, SYSTEM_PROMPT)
    display_result("📋 Patient History Analysis", result, "blue")
