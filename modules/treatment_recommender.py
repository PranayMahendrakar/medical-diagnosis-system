"""Module 5: Treatment Recommendation System - Evidence-based treatment planning."""

from . import console, chat, get_multiline_input, display_result, display_warning, Prompt

SYSTEM_PROMPT = """You are a clinical treatment specialist focused on evidence-based medicine.
Your expertise includes:
1. Current treatment guidelines from major medical societies
2. First-line, second-line, and alternative therapies
3. Patient-specific treatment considerations
4. Contraindications and precautions
5. Treatment monitoring and adjustment

Always reference guideline sources and strength of evidence (Grade A, B, C, D)."""

def run():
    console.print("[bold cyan]💊 Treatment Recommendation System[/bold cyan]")
    console.print("[dim]Evidence-based treatment planning[/dim]\n")
    
    display_warning("Treatment recommendations are for educational purposes only. Always consult clinical guidelines and specialists.")
    
    mode = Prompt.ask(
        "\n[green]Treatment planning mode[/green]",
        choices=["guideline-based", "personalized", "comparison", "step-therapy"],
        default="guideline-based"
    )
    
    diagnosis = Prompt.ask("[green]Confirmed or suspected diagnosis[/green]")
    
    console.print("\n[yellow]Enter patient information (age, comorbidities, allergies, current meds):[/yellow]")
    patient_info = get_multiline_input()
    
    if mode == "guideline-based":
        prompt = f"""Provide guideline-based treatment recommendations:

Diagnosis: {diagnosis}
Patient Information: {patient_info}

Treatment Plan:
1. 📋 GUIDELINE SUMMARY
   - Relevant guidelines (AHA, ACC, ADA, etc.)
   - Publication year
   - Strength of recommendations

2. 💊 FIRST-LINE THERAPY
   - Medication(s) of choice
   - Dosing recommendations
   - Duration of therapy
   - Evidence grade

3. 🔄 ALTERNATIVE THERAPIES
   - Second-line options
   - When to use alternatives
   - Evidence comparison

4. 🚫 CONTRAINDICATIONS
   - Absolute contraindications
   - Relative contraindications
   - This patient's specific concerns

5. 📊 MONITORING
   - Parameters to monitor
   - Frequency of monitoring
   - Target values

6. 🎯 TREATMENT GOALS
   - Short-term goals
   - Long-term goals
   - Measurable outcomes

7. 💡 NON-PHARMACOLOGICAL
   - Lifestyle modifications
   - Diet recommendations
   - Activity guidance"""

    elif mode == "personalized":
        console.print("\n[yellow]Enter specific patient considerations:[/yellow]")
        considerations = get_multiline_input()
        
        prompt = f"""Create personalized treatment plan:

Diagnosis: {diagnosis}
Patient Information: {patient_info}
Special Considerations: {considerations}

Personalized Plan:
1. 🧬 PATIENT-SPECIFIC FACTORS
   - Relevant comorbidities
   - Drug metabolism considerations
   - Adherence factors

2. 💊 TAILORED MEDICATION SELECTION
   - Best choice for THIS patient
   - Rationale for selection
   - Avoided options and why

3. 📏 INDIVIDUALIZED DOSING
   - Starting dose
   - Titration schedule
   - Adjustments for patient factors

4. 🔗 DRUG INTERACTIONS
   - With current medications
   - Management strategies

5. 💰 PRACTICAL CONSIDERATIONS
   - Cost considerations
   - Insurance coverage tips
   - Generic availability

6. 📅 FOLLOW-UP PLAN
   - Visit schedule
   - Labs/tests needed
   - When to call provider

7. 📚 PATIENT EDUCATION
   - Key points to discuss
   - Warning signs to report"""

    elif mode == "comparison":
        console.print("\n[yellow]Enter treatments to compare (comma-separated):[/yellow]")
        treatments = Prompt.ask("[green]Treatments[/green]")
        
        prompt = f"""Compare treatment options:

Diagnosis: {diagnosis}
Patient Information: {patient_info}
Treatments to Compare: {treatments}

Comparison Analysis:
1. 📊 EFFICACY COMPARISON
   | Treatment | Efficacy | NNT | Evidence Grade |
   |-----------|----------|-----|----------------|
   (Fill for each treatment)

2. ⚠️ SAFETY COMPARISON
   | Treatment | Common Side Effects | Serious Risks | NNH |
   |-----------|---------------------|---------------|-----|
   (Fill for each treatment)

3. 💊 DOSING COMPARISON
   - Frequency
   - Route of administration
   - Complexity

4. 🔗 INTERACTION PROFILES
   - Drug-drug interactions
   - Drug-disease interactions

5. 💰 COST COMPARISON
   - Relative costs
   - Insurance considerations

6. 🎯 RECOMMENDATION
   - Best choice for this patient
   - Rationale
   - Second choice with reasoning"""

    else:  # step-therapy
        prompt = f"""Develop step-therapy protocol:

Diagnosis: {diagnosis}
Patient Information: {patient_info}

Step-Therapy Ladder:
1. 📈 STEP 1: INITIAL THERAPY
   - First-line treatment
   - Duration before escalation
   - Success criteria

2. 📈 STEP 2: INTENSIFICATION
   - Add-on vs switch
   - Timing triggers
   - Expected response

3. 📈 STEP 3: ADVANCED THERAPY
   - Specialist involvement
   - Advanced medications
   - Combination strategies

4. 📈 STEP 4: REFRACTORY DISEASE
   - Options for treatment-resistant cases
   - Experimental/off-label options
   - Referral recommendations

5. 📉 DE-ESCALATION PROTOCOL
   - When to step down
   - How to safely reduce
   - Monitoring during de-escalation

6. 🔄 SWITCHING CRITERIA
   - When to switch vs add
   - Washout periods if needed"""

    console.print("\n[yellow]Generating treatment recommendations...[/yellow]\n")
    result = chat(prompt, SYSTEM_PROMPT)
    display_result("💊 Treatment Recommendations", result, "blue")
