"""Module 7: Risk Assessment Calculator - Disease and complication risk analysis."""

from . import console, chat, get_multiline_input, display_result, Prompt

SYSTEM_PROMPT = """You are a clinical risk assessment specialist. Your expertise includes:
1. Validated risk scoring systems (Framingham, CHADS2, Wells, etc.)
2. Risk factor identification and quantification
3. Absolute vs relative risk interpretation
4. Risk communication to patients
5. Risk-based treatment thresholds

Always use validated tools and explain limitations of risk calculations."""

def run():
    console.print("[bold cyan]📊 Risk Assessment Calculator[/bold cyan]")
    console.print("[dim]Disease and complication risk analysis[/dim]\n")
    
    risk_type = Prompt.ask(
        "[green]Risk assessment type[/green]",
        choices=["cardiovascular", "stroke", "vte", "bleeding", "diabetes", "surgical", "falls", "custom"],
        default="cardiovascular"
    )
    
    console.print(f"\n[yellow]Enter patient data for {risk_type} risk assessment:[/yellow]")
    patient_data = get_multiline_input()
    
    if risk_type == "cardiovascular":
        prompt = f"""Calculate cardiovascular risk:

Patient Data:
{patient_data}

Assessment:
1. 📊 ASCVD RISK CALCULATION
   - 10-year ASCVD risk: ___%
   - Risk category: Low/Borderline/Intermediate/High
   - Component breakdown

2. 🫀 FRAMINGHAM RISK
   - 10-year CHD risk: ___%
   - Risk factors contributing

3. 📈 RISK ENHANCERS
   - Family history
   - Metabolic syndrome
   - CKD
   - Inflammatory conditions
   - Ethnicity factors

4. 🎯 TREATMENT THRESHOLDS
   - Statin therapy indication
   - Aspirin consideration
   - Blood pressure targets

5. 🔄 MODIFIABLE FACTORS
   - Factors patient can change
   - Expected risk reduction

6. 📅 MONITORING PLAN
   - Reassessment timeline
   - Parameters to track"""

    elif risk_type == "stroke":
        prompt = f"""Calculate stroke risk:

Patient Data:
{patient_data}

Assessment:
1. 📊 CHA₂DS₂-VASc SCORE (if AFib)
   - Score: __/9
   - Annual stroke risk: ___%
   - Anticoagulation recommendation

2. 🧠 STROKE RISK FACTORS
   - Modifiable factors
   - Non-modifiable factors
   - Cumulative risk

3. 💊 ANTICOAGULATION DECISION
   - HAS-BLED score: __/9
   - Risk-benefit analysis
   - Recommended therapy

4. 🔄 SECONDARY PREVENTION
   - Post-stroke risk assessment
   - Recurrence prevention

5. 📋 RECOMMENDATIONS
   - Treatment thresholds met
   - Monitoring needs"""

    elif risk_type == "vte":
        prompt = f"""Calculate VTE risk:

Patient Data:
{patient_data}

Assessment:
1. 📊 WELLS SCORE (DVT)
   - Score: __
   - Probability: Low/Moderate/High
   - Next steps based on score

2. 📊 WELLS SCORE (PE)
   - Score: __
   - Probability: Low/Moderate/High
   - Testing recommendations

3. 🏥 PADUA SCORE (Hospitalized)
   - Score: __/20
   - Prophylaxis indication

4. 💊 CAPRINI SCORE (Surgical)
   - Score: __
   - Risk category
   - Prophylaxis recommendations

5. 🩸 BLEEDING RISK
   - Balance with thrombosis risk
   - Prophylaxis selection

6. 📋 RECOMMENDATIONS
   - Prophylaxis needed: Yes/No
   - Type and duration"""

    elif risk_type == "bleeding":
        prompt = f"""Calculate bleeding risk:

Patient Data:
{patient_data}

Assessment:
1. 📊 HAS-BLED SCORE
   - Score: __/9
   - Annual major bleeding risk: ___%
   - Components breakdown

2. 🩸 BLEEDING RISK FACTORS
   - Modifiable factors
   - Non-modifiable factors
   - Drug-related factors

3. ⚖️ RISK-BENEFIT ANALYSIS
   - Thrombotic risk vs bleeding risk
   - Net clinical benefit

4. 💊 MANAGEMENT STRATEGIES
   - Address modifiable factors
   - Drug selection considerations
   - Monitoring recommendations

5. 📋 RECOMMENDATIONS
   - Anticoagulation safe? Yes/No/Cautious
   - Modifications needed"""

    else:
        prompt = f"""Calculate {risk_type} risk:

Patient Data:
{patient_data}

Comprehensive Risk Assessment:
1. 📊 VALIDATED SCORE
   - Applicable scoring system
   - Score calculation
   - Risk category

2. 🎯 RISK FACTORS IDENTIFIED
   - Major risk factors
   - Minor risk factors
   - Cumulative assessment

3. 📈 QUANTIFIED RISK
   - Absolute risk: ___%
   - Relative risk vs average
   - Number needed to harm

4. 🔄 MODIFIABLE FACTORS
   - Factors that can be changed
   - Expected impact of modification

5. 💊 RISK-BASED INTERVENTIONS
   - Threshold for treatment
   - Preventive measures

6. 📅 MONITORING
   - Reassessment timeline
   - Warning signs"""

    console.print("\n[yellow]Calculating risk assessment...[/yellow]\n")
    result = chat(prompt, SYSTEM_PROMPT)
    display_result("📊 Risk Assessment Results", result, "yellow")
