"""Module 9: Clinical Decision Support - AI-assisted clinical decision making."""

from . import console, chat, get_multiline_input, display_result, display_warning, Prompt

SYSTEM_PROMPT = """You are a clinical decision support specialist. Your role is to:
1. Help clinicians navigate complex clinical scenarios
2. Apply clinical guidelines to specific patient situations
3. Weigh benefits vs risks of different approaches
4. Consider patient preferences and values
5. Support shared decision-making

Always present balanced options and acknowledge uncertainty where it exists."""

def run():
    console.print("[bold cyan]🧠 Clinical Decision Support[/bold cyan]")
    console.print("[dim]AI-assisted clinical decision making[/dim]\n")
    
    display_warning("Clinical decisions should always involve qualified healthcare providers.")
    
    mode = Prompt.ask(
        "\n[green]Decision support mode[/green]",
        choices=["diagnostic-dilemma", "treatment-choice", "goals-of-care", "triage", "disposition"],
        default="treatment-choice"
    )
    
    console.print("\n[yellow]Enter the clinical scenario:[/yellow]")
    scenario = get_multiline_input()
    
    if mode == "diagnostic-dilemma":
        prompt = f"""Help navigate this diagnostic dilemma:

Scenario:
{scenario}

Decision Support:
1. 🤔 DIAGNOSTIC UNCERTAINTY ANALYSIS
   - What makes this case difficult?
   - Competing diagnoses
   - Atypical features

2. 📊 PROBABILITY ASSESSMENT
   - Pre-test probabilities for each diagnosis
   - Key differentiating features

3. 🧪 RECOMMENDED TESTING STRATEGY
   - High-yield tests
   - Test characteristics (sensitivity/specificity)
   - Post-test probability implications

4. 🔀 DECISION TREE
   - If test positive → 
   - If test negative → 
   - If inconclusive → 

5. ⏰ TIME SENSITIVITY
   - Urgency of diagnosis
   - Empiric treatment while awaiting results?

6. 📋 RECOMMENDATION
   - Most prudent next step
   - Rationale
   - Alternative approaches"""

    elif mode == "treatment-choice":
        console.print("\n[yellow]Enter treatment options being considered:[/yellow]")
        options = get_multiline_input()
        
        prompt = f"""Help decide between treatment options:

Clinical Scenario:
{scenario}

Options Being Considered:
{options}

Decision Analysis:
1. ⚖️ RISK-BENEFIT ANALYSIS
   For each option:
   | Option | Benefits | Risks | NNT/NNH |
   |--------|----------|-------|---------|
   
2. 📚 EVIDENCE QUALITY
   - Guideline recommendations
   - Evidence grade for each option
   - Knowledge gaps

3. 👤 PATIENT FACTORS
   - Which option aligns with patient preferences?
   - Quality of life considerations
   - Practical factors (adherence, cost)

4. 🎯 GOALS ALIGNMENT
   - Which option best achieves treatment goals?
   - Short-term vs long-term considerations

5. 🔄 REVERSIBILITY
   - Can decision be reversed if needed?
   - Exit strategies for each option

6. 📋 RECOMMENDATION
   - Suggested approach
   - Rationale
   - How to present options to patient"""

    elif mode == "goals-of-care":
        prompt = f"""Facilitate goals of care discussion:

Clinical Scenario:
{scenario}

Goals of Care Framework:
1. 📊 PROGNOSIS ASSESSMENT
   - Disease trajectory
   - Expected outcomes with/without intervention
   - Uncertainty acknowledgment

2. 🎯 VALUE CLARIFICATION
   - What matters most to this patient?
   - Quality vs quantity of life
   - Acceptable functional states

3. 📋 TREATMENT OPTIONS
   - Full aggressive care
   - Limited interventions
   - Comfort-focused care
   - Hospice eligibility

4. 🗣️ COMMUNICATION FRAMEWORK
   - How to discuss prognosis
   - Key questions to ask
   - How to respond to emotions

5. 📝 DOCUMENTATION
   - Code status clarification
   - Specific interventions accepted/declined
   - Healthcare proxy involvement

6. 🔄 FOLLOW-UP
   - When to revisit goals
   - Triggers for re-discussion"""

    elif mode == "triage":
        prompt = f"""Assist with triage decision:

Clinical Scenario:
{scenario}

Triage Assessment:
1. 🚨 ACUITY LEVEL
   - ESI Level: 1/2/3/4/5
   - Rationale for level

2. ⚠️ RED FLAGS
   - Life-threatening features
   - Time-sensitive conditions

3. ⏰ TIME TO PROVIDER
   - Immediate (minutes)
   - Urgent (< 1 hour)
   - Less urgent (1-2 hours)
   - Non-urgent (> 2 hours)

4. 📍 APPROPRIATE SETTING
   - Resuscitation bay
   - Monitored bed
   - Standard ED bed
   - Fast track
   - Urgent care appropriate?

5. 🧪 IMMEDIATE NEEDS
   - Tests to order at triage
   - Interventions before provider

6. 📋 HANDOFF COMMUNICATION
   - Key information for provider
   - Concerns to highlight"""

    else:  # disposition
        prompt = f"""Assist with disposition decision:

Clinical Scenario:
{scenario}

Disposition Analysis:
1. 🏥 ADMISSION CRITERIA
   - Does patient meet admission criteria?
   - Specific criteria applied

2. 📊 RISK STRATIFICATION
   - Safe for discharge?
   - Risk scores applicable
   - Adverse outcome likelihood

3. 🔀 DISPOSITION OPTIONS
   - Home with self-care
   - Home with services
   - Observation unit
   - Inpatient admission
   - ICU admission
   - Transfer to higher level

4. ✅ DISCHARGE REQUIREMENTS
   - Clinical stability criteria
   - Social support assessment
   - Follow-up arranged

5. ⚠️ RETURN PRECAUTIONS
   - Specific warnings to give
   - When to return immediately

6. 📋 RECOMMENDATION
   - Suggested disposition
   - Rationale
   - Contingency plans"""

    console.print("\n[yellow]Analyzing clinical decision...[/yellow]\n")
    result = chat(prompt, SYSTEM_PROMPT)
    display_result("🧠 Clinical Decision Support", result, "green")
