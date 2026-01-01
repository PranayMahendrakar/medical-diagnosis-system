"""Module 4: Differential Diagnosis Generator - AI-powered diagnostic reasoning."""

from . import console, chat, get_multiline_input, display_result, Prompt

SYSTEM_PROMPT = """You are an expert diagnostician skilled in generating comprehensive differential diagnoses.
Your approach includes:
1. Systematic consideration of all organ systems
2. Bayesian reasoning with pre-test probabilities
3. Recognition of common vs rare conditions ("common things are common")
4. Identification of "cannot miss" diagnoses
5. Pattern recognition for syndrome identification

Structure differentials by probability and organize by urgency."""

def run():
    console.print("[bold cyan]🔍 Differential Diagnosis Generator[/bold cyan]")
    console.print("[dim]AI-powered diagnostic reasoning and probability assessment[/dim]\n")
    
    mode = Prompt.ask(
        "[green]Diagnostic approach[/green]",
        choices=["comprehensive", "focused", "rule-out", "pattern-match"],
        default="comprehensive"
    )
    
    console.print("\n[bold]Enter Clinical Information:[/bold]")
    age = Prompt.ask("[green]Patient age[/green]")
    sex = Prompt.ask("[green]Sex[/green]", choices=["male", "female", "other"])
    chief_complaint = Prompt.ask("[green]Chief complaint[/green]")
    
    console.print("\n[yellow]Enter additional clinical details (symptoms, signs, labs):[/yellow]")
    clinical_info = get_multiline_input()
    
    if mode == "comprehensive":
        prompt = f"""Generate comprehensive differential diagnosis:

Patient: {age} year old {sex}
Chief Complaint: {chief_complaint}

Clinical Information:
{clinical_info}

Provide:
1. 🎯 TOP DIFFERENTIAL DIAGNOSES
   Rank by probability with estimated likelihood:
   
   | Diagnosis | Probability | Key Supporting Features |
   |-----------|-------------|------------------------|
   | #1        | ___%        | Features...            |
   | #2        | ___%        | Features...            |
   (Continue for top 10)

2. 🚨 CANNOT-MISS DIAGNOSES
   - Life-threatening conditions to rule out
   - Even if low probability

3. 🔬 DIAGNOSTIC CRITERIA CHECK
   - Which criteria are met for top diagnoses
   - Which are missing

4. 🧪 RECOMMENDED WORKUP
   - Tests to differentiate between top diagnoses
   - Priority order

5. 📊 PROBABILITY MODIFIERS
   - What findings would increase/decrease each diagnosis
   - "If X is positive, probability of Y increases to..."

6. 🔄 DIAGNOSTIC ALGORITHM
   - Step-by-step approach to narrow differential"""

    elif mode == "focused":
        system = Prompt.ask("[green]Focus system[/green]",
                          choices=["cardiac", "pulmonary", "neuro", "gi", "renal", "endocrine", "heme", "rheum", "id"],
                          default="cardiac")
        
        prompt = f"""Generate focused {system} differential:

Patient: {age} year old {sex}
Chief Complaint: {chief_complaint}
System Focus: {system}

Clinical Information:
{clinical_info}

Provide {system}-focused differential:
1. 🎯 SYSTEM-SPECIFIC DIAGNOSES
   - Primary {system} conditions
   - Ranked by probability

2. 🔗 RELATED SYSTEM INVOLVEMENT
   - Multi-system conditions presenting as {system}
   - Secondary involvement from other organs

3. 📋 DIAGNOSTIC CRITERIA
   - Specific criteria for top diagnoses
   - How patient fits/doesn't fit

4. 🧪 TARGETED WORKUP
   - {system}-specific tests
   - Imaging recommendations
   - Specialty referrals

5. ⚠️ RED FLAGS
   - Concerning features in this presentation"""

    elif mode == "rule-out":
        condition = Prompt.ask("[green]Condition to rule out[/green]")
        
        prompt = f"""Rule-out analysis for {condition}:

Patient: {age} year old {sex}
Chief Complaint: {chief_complaint}
Condition to Rule Out: {condition}

Clinical Information:
{clinical_info}

Analyze:
1. 📊 PRE-TEST PROBABILITY
   - Baseline risk for this patient
   - Risk factors present
   - Estimated pre-test probability: ___%

2. ✅ SUPPORTING FEATURES
   - Findings suggesting {condition}
   - Sensitivity of each feature

3. ❌ OPPOSING FEATURES
   - Findings arguing against {condition}
   - Specificity of each feature

4. 🧪 RECOMMENDED TESTING
   - Tests to definitively rule out
   - Sensitivity/specificity of tests
   - Post-test probability calculations

5. 🎯 CLINICAL DECISION
   - Can {condition} be safely ruled out?
   - Confidence level
   - What additional info would help

6. 📋 DOCUMENTATION
   - How to document clinical reasoning"""

    else:  # pattern-match
        prompt = f"""Pattern-based diagnostic reasoning:

Patient: {age} year old {sex}
Chief Complaint: {chief_complaint}

Clinical Information:
{clinical_info}

Pattern Analysis:
1. 🧩 RECOGNIZED PATTERNS
   - Classic syndrome presentations matching this case
   - "Aunt Minnie" diagnoses

2. 📚 CLINICAL PEARLS
   - Pathognomonic features present
   - Classic associations

3. 🎭 MIMICS AND LOOK-ALIKES
   - Conditions that mimic this presentation
   - How to differentiate

4. 🔍 ATYPICAL PRESENTATIONS
   - Could this be an atypical presentation of common disease?
   - Population-specific variations

5. 🧬 UNIFYING DIAGNOSIS
   - Can one diagnosis explain all findings?
   - Occam's razor application

6. 📊 PATTERN CONFIDENCE
   - How well does this match known patterns
   - Missing elements from classic presentation"""

    console.print("\n[yellow]Generating differential diagnosis...[/yellow]\n")
    result = chat(prompt, SYSTEM_PROMPT)
    display_result("🔍 Differential Diagnosis", result, "green")
