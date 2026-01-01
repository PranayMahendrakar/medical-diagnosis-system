"""Module 6: Drug Interaction Checker - Medication safety analysis."""

from . import console, chat, get_multiline_input, display_result, display_critical, display_warning, Prompt

SYSTEM_PROMPT = """You are a clinical pharmacology expert specializing in drug interactions.
Your knowledge includes:
1. Pharmacokinetic interactions (CYP450, P-glycoprotein, etc.)
2. Pharmacodynamic interactions (additive, synergistic, antagonistic)
3. Drug-disease interactions
4. Drug-food interactions
5. Clinical significance assessment and management strategies

Always categorize interactions by severity: Major, Moderate, Minor."""

def run():
    console.print("[bold cyan]💉 Drug Interaction Checker[/bold cyan]")
    console.print("[dim]Comprehensive medication safety analysis[/dim]\n")
    
    display_warning("Drug interaction checking is for educational purposes. Always verify with clinical pharmacist.")
    
    mode = Prompt.ask(
        "\n[green]Analysis mode[/green]",
        choices=["medication-list", "new-drug", "disease-interaction", "food-interaction"],
        default="medication-list"
    )
    
    if mode == "medication-list":
        console.print("\n[yellow]Enter current medications (one per line, include dose):[/yellow]")
        medications = get_multiline_input()
        
        prompt = f"""Analyze drug interactions in this medication list:

Medications:
{medications}

Interaction Analysis:
1. 🚨 MAJOR INTERACTIONS (Avoid combination)
   For each:
   - Drugs involved
   - Mechanism
   - Clinical consequence
   - Management: Avoid/Monitor/Adjust dose

2. ⚠️ MODERATE INTERACTIONS (Use with caution)
   For each:
   - Drugs involved
   - Mechanism
   - Clinical consequence
   - Recommended monitoring

3. 📝 MINOR INTERACTIONS (Usually safe)
   - Drugs involved
   - Awareness points

4. 🔬 PHARMACOKINETIC ANALYSIS
   - CYP450 interactions
   - Inducers/Inhibitors present
   - Expected effects on drug levels

5. 💊 PHARMACODYNAMIC ANALYSIS
   - Additive effects
   - Synergistic effects
   - Antagonistic effects

6. 📋 RECOMMENDATIONS
   - Priority concerns
   - Monitoring parameters
   - Potential alternatives"""

    elif mode == "new-drug":
        console.print("\n[yellow]Enter current medications (one per line):[/yellow]")
        current_meds = get_multiline_input()
        new_drug = Prompt.ask("\n[green]New medication to add[/green]")
        indication = Prompt.ask("[green]Indication for new drug[/green]")
        
        prompt = f"""Check interactions for adding new medication:

Current Medications:
{current_meds}

New Medication: {new_drug}
Indication: {indication}

Analysis:
1. 🔍 INTERACTION SCREENING
   Check {new_drug} against each current medication:
   
   | Current Med | Interaction | Severity | Management |
   |-------------|-------------|----------|------------|
   (Fill for each)

2. 🚨 CRITICAL INTERACTIONS
   - Any combinations to avoid?
   - Contraindications present?

3. 📊 CUMULATIVE EFFECTS
   - Combined anticholinergic burden
   - QTc prolongation risk
   - Sedation accumulation
   - Bleeding risk assessment

4. 🔬 METABOLISM ANALYSIS
   - How {new_drug} is metabolized
   - Effects of current meds on its metabolism
   - Effects of {new_drug} on other drugs' metabolism

5. ✅ SAFETY RECOMMENDATIONS
   - Safe to add? Yes/No/With modifications
   - Required monitoring
   - Dosing adjustments needed
   - Timing recommendations

6. 🔄 ALTERNATIVES
   - If not safe, suggest alternatives
   - Safer options for same indication"""

    elif mode == "disease-interaction":
        console.print("\n[yellow]Enter medications (one per line):[/yellow]")
        medications = get_multiline_input()
        console.print("\n[yellow]Enter medical conditions (one per line):[/yellow]")
        conditions = get_multiline_input()
        
        prompt = f"""Analyze drug-disease interactions:

Medications:
{medications}

Medical Conditions:
{conditions}

Drug-Disease Interaction Analysis:
1. 🚨 CONTRAINDICATED COMBINATIONS
   | Drug | Condition | Risk | Recommendation |
   |------|-----------|------|----------------|
   (List all contraindications)

2. ⚠️ USE WITH CAUTION
   | Drug | Condition | Concern | Monitoring |
   |------|-----------|---------|------------|
   (List precautions)

3. 📉 DOSE ADJUSTMENTS NEEDED
   - Renal impairment adjustments
   - Hepatic impairment adjustments
   - Other condition-based adjustments

4. 🔍 DISEASE EXACERBATION RISKS
   - Medications that may worsen conditions
   - Mechanisms
   - Monitoring strategies

5. 💊 OPTIMIZATION OPPORTUNITIES
   - Medications that help multiple conditions
   - Consolidation opportunities

6. 📋 OVERALL ASSESSMENT
   - Safety of current regimen
   - Priority modifications
   - Monitoring plan"""

    else:  # food-interaction
        console.print("\n[yellow]Enter medications (one per line):[/yellow]")
        medications = get_multiline_input()
        
        prompt = f"""Analyze drug-food interactions:

Medications:
{medications}

Food Interaction Analysis:
1. 🥗 FOOD-TIMING REQUIREMENTS
   | Medication | Take With Food? | Specific Timing | Reason |
   |------------|-----------------|-----------------|--------|
   (Fill for each medication)

2. 🚫 FOODS TO AVOID
   | Medication | Avoid | Consequence | Severity |
   |------------|-------|-------------|----------|
   - Grapefruit interactions
   - High-vitamin K foods (warfarin)
   - Tyramine-rich foods (MAOIs)
   - Calcium/dairy effects
   - Alcohol interactions

3. 🥛 ABSORPTION INTERACTIONS
   - Medications affected by food
   - Specific nutrients that interfere
   - Timing recommendations

4. 📋 PATIENT INSTRUCTIONS
   - Simple instructions per medication
   - Foods to avoid summary
   - Timing schedule suggestion

5. 💡 PRACTICAL TIPS
   - How to remember timing
   - Common mistakes to avoid"""

    console.print("\n[yellow]Analyzing drug interactions...[/yellow]\n")
    result = chat(prompt, SYSTEM_PROMPT)
    
    if "major" in result.lower() or "contraindicated" in result.lower() or "avoid" in result.lower():
        display_critical("Major drug interactions detected - Review carefully!")
    
    display_result("💉 Drug Interaction Analysis", result, "red")
