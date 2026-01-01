"""Module 2: Symptom Assessment Engine - Systematic symptom evaluation."""

from . import console, chat, get_multiline_input, display_result, display_warning, Prompt

SYSTEM_PROMPT = """You are a symptom assessment specialist. Your role is to:
1. Systematically evaluate reported symptoms using OPQRST framework
2. Identify associated symptoms and their relationships
3. Assess symptom severity and functional impact
4. Recognize symptom patterns suggesting specific conditions
5. Flag emergency symptoms requiring immediate attention

Use clinical reasoning to prioritize and categorize symptoms."""

def run():
    console.print("[bold cyan]🩺 Symptom Assessment Engine[/bold cyan]")
    console.print("[dim]Systematic evaluation of patient symptoms[/dim]\n")
    
    mode = Prompt.ask(
        "[green]Assessment type[/green]",
        choices=["comprehensive", "single-symptom", "opqrst", "emergency-screen"],
        default="comprehensive"
    )
    
    if mode == "comprehensive":
        console.print("\n[yellow]Enter all patient symptoms:[/yellow]")
        symptoms = get_multiline_input()
        
        prompt = f"""Perform comprehensive symptom assessment:

Symptoms: {symptoms}

Analyze:
1. 🎯 PRIMARY SYMPTOMS
   - Chief complaint identification
   - Severity ranking (1-10)

2. 🔗 ASSOCIATED SYMPTOMS
   - Related symptoms
   - Symptom clusters

3. ⏰ TEMPORAL PATTERNS
   - Onset and duration
   - Progression patterns
   - Triggers and relievers

4. 📊 SYMPTOM SEVERITY
   - Impact on daily activities
   - Quality of life assessment

5. 🚨 RED FLAG SYMPTOMS
   - Emergency indicators
   - Urgent attention needed

6. 🔄 REVIEW OF SYSTEMS
   - Constitutional
   - Cardiovascular
   - Respiratory
   - Gastrointestinal
   - Neurological
   - Musculoskeletal

7. 🧩 PATTERN RECOGNITION
   - Syndrome suggestions
   - Differential clues"""

    elif mode == "single-symptom":
        symptom = Prompt.ask("[green]Primary symptom[/green]")
        duration = Prompt.ask("[green]Duration[/green]")
        severity = Prompt.ask("[green]Severity (1-10)[/green]")
        
        console.print("\n[yellow]Additional details about this symptom:[/yellow]")
        details = get_multiline_input()
        
        prompt = f"""Deep analysis of single symptom:

Symptom: {symptom}
Duration: {duration}
Severity: {severity}/10
Additional details: {details}

Provide:
1. 📋 SYMPTOM CHARACTERIZATION
   - Nature and quality
   - Location and radiation
   - Timing patterns

2. 🔍 DIFFERENTIAL DIAGNOSIS
   - Most likely causes
   - Less common but important causes
   - Cannot-miss diagnoses

3. 🧪 RECOMMENDED WORKUP
   - History questions to ask
   - Physical exam focus
   - Laboratory tests
   - Imaging if indicated

4. ⚠️ WARNING SIGNS
   - When to seek emergency care
   - Progression indicators

5. 📈 EXPECTED COURSE
   - Natural history
   - With treatment expectations"""

    elif mode == "opqrst":
        console.print("\n[bold]OPQRST Assessment Framework[/bold]")
        onset = Prompt.ask("[green]Onset (when did it start?)[/green]")
        provocation = Prompt.ask("[green]Provocation/Palliation (what makes it better/worse?)[/green]")
        quality = Prompt.ask("[green]Quality (describe the feeling)[/green]")
        radiation = Prompt.ask("[green]Radiation/Region (where is it? does it spread?)[/green]")
        severity = Prompt.ask("[green]Severity (1-10)[/green]")
        timing = Prompt.ask("[green]Timing (constant? intermittent? pattern?)[/green]")
        
        prompt = f"""OPQRST symptom analysis:

O - Onset: {onset}
P - Provocation/Palliation: {provocation}
Q - Quality: {quality}
R - Radiation/Region: {radiation}
S - Severity: {severity}/10
T - Timing: {timing}

Provide detailed analysis:
1. 🎯 CLINICAL INTERPRETATION
   - What this pattern suggests
   - Pathophysiological correlation

2. 🩺 DIFFERENTIAL DIAGNOSIS
   - Ranked by likelihood
   - Key differentiating features

3. 🚨 CRITICAL CONSIDERATIONS
   - Life-threatening causes to rule out
   - Emergency indicators

4. 📊 SEVERITY CLASSIFICATION
   - Mild/Moderate/Severe
   - Functional impact assessment

5. 📋 NEXT STEPS
   - Immediate actions needed
   - Further evaluation required"""

    else:  # emergency-screen
        display_warning("Emergency Symptom Screening - For Education Only")
        console.print("\n[yellow]Enter symptoms for emergency screening:[/yellow]")
        symptoms = get_multiline_input()
        
        prompt = f"""EMERGENCY SYMPTOM SCREENING:

Symptoms: {symptoms}

Evaluate for emergency conditions:
1. 🚨 IMMEDIATE LIFE THREATS
   - Cardiac emergencies (ACS, arrhythmias)
   - Respiratory emergencies
   - Neurological emergencies (stroke, seizure)
   - Trauma indicators

2. ⚡ URGENT CONDITIONS
   - Requires same-day evaluation
   - Risk of rapid deterioration

3. 🔴 RED FLAG CHECKLIST
   - Chest pain characteristics
   - Neurological deficits
   - Severe pain indicators
   - Vital sign abnormalities

4. 📞 RECOMMENDED ACTION
   - Emergency room: YES/NO
   - Urgency level: Immediate/Hours/Days

5. ⏰ TIME-SENSITIVE CONDITIONS
   - "Time is muscle" considerations
   - "Time is brain" considerations

DISCLAIMER: This is educational only. Call emergency services for real emergencies."""

    console.print("\n[yellow]Assessing symptoms...[/yellow]\n")
    result = chat(prompt, SYSTEM_PROMPT)
    display_result("🩺 Symptom Assessment Results", result, "cyan")
