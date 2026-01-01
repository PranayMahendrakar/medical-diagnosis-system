"""Module 3: Lab Results Interpreter - Clinical laboratory analysis."""

from . import console, chat, get_multiline_input, display_result, display_critical, Prompt

SYSTEM_PROMPT = """You are a clinical laboratory medicine specialist. Your expertise includes:
1. Interpretation of complete blood counts, metabolic panels, liver/kidney function
2. Understanding reference ranges and critical values
3. Pattern recognition in lab abnormalities
4. Correlation of lab findings with clinical presentation
5. Recommending follow-up testing

Always note critical values requiring immediate attention."""

def run():
    console.print("[bold cyan]🧪 Lab Results Interpreter[/bold cyan]")
    console.print("[dim]Clinical interpretation of laboratory findings[/dim]\n")
    
    lab_type = Prompt.ask(
        "[green]Lab panel type[/green]",
        choices=["cbc", "cmp", "lipid", "liver", "thyroid", "cardiac", "coagulation", "urinalysis", "custom"],
        default="cmp"
    )
    
    console.print(f"\n[yellow]Enter {lab_type.upper()} results:[/yellow]")
    console.print("[dim]Format: Test Name: Value (Units) - one per line[/dim]")
    results = get_multiline_input()
    
    clinical_context = Prompt.ask("\n[green]Clinical context (optional)[/green]", default="")
    
    if lab_type == "cbc":
        prompt = f"""Interpret Complete Blood Count:

Results:
{results}

Clinical Context: {clinical_context}

Analyze:
1. 🔴 RED BLOOD CELLS
   - Hemoglobin/Hematocrit interpretation
   - RBC indices (MCV, MCH, MCHC, RDW)
   - Anemia classification if present

2. ⚪ WHITE BLOOD CELLS
   - Total WBC interpretation
   - Differential analysis
   - Infection vs inflammation patterns

3. 🟣 PLATELETS
   - Count interpretation
   - Thrombocytopenia/thrombocytosis causes

4. 🚨 CRITICAL VALUES
   - Values requiring immediate attention
   - Urgent clinical correlation needed

5. 🔗 CLINICAL CORRELATION
   - Pattern recognition
   - Likely diagnoses
   - Recommended follow-up tests"""

    elif lab_type == "cmp":
        prompt = f"""Interpret Comprehensive Metabolic Panel:

Results:
{results}

Clinical Context: {clinical_context}

Analyze:
1. 🫀 ELECTROLYTES
   - Sodium, Potassium, Chloride, CO2
   - Acid-base implications
   - Correction calculations if needed

2. 🧪 KIDNEY FUNCTION
   - BUN, Creatinine, eGFR
   - Acute vs chronic kidney disease
   - Staging if applicable

3. 🔶 GLUCOSE
   - Fasting vs random interpretation
   - Diabetes screening/monitoring

4. 🫁 LIVER ENZYMES (if included)
   - AST, ALT patterns
   - Hepatocellular vs cholestatic

5. ⚠️ CRITICAL VALUES
   - Life-threatening abnormalities
   - Immediate actions required

6. 📊 ANION GAP CALCULATION
   - If applicable
   - Differential for abnormal gap"""

    elif lab_type == "lipid":
        prompt = f"""Interpret Lipid Panel:

Results:
{results}

Clinical Context: {clinical_context}

Analyze:
1. 📊 LIPID ANALYSIS
   - Total Cholesterol interpretation
   - LDL-C (calculated and measured)
   - HDL-C assessment
   - Triglycerides

2. 🫀 CARDIOVASCULAR RISK
   - Risk stratification
   - Treatment targets based on risk
   - Non-HDL cholesterol

3. 🧬 PATTERN RECOGNITION
   - Familial dyslipidemia patterns
   - Secondary causes

4. 💊 TREATMENT IMPLICATIONS
   - Statin candidacy
   - Lifestyle modifications
   - Target goals

5. 📈 MONITORING
   - Follow-up recommendations
   - Treatment response expectations"""

    elif lab_type == "cardiac":
        prompt = f"""Interpret Cardiac Markers:

Results:
{results}

Clinical Context: {clinical_context}

URGENT ANALYSIS:
1. 🚨 TROPONIN INTERPRETATION
   - Acute MI criteria
   - Troponin kinetics
   - Non-ACS causes of elevation

2. 🫀 BNP/NT-proBNP
   - Heart failure assessment
   - Severity correlation
   - Confounding factors

3. ⚡ RISK STRATIFICATION
   - ACS probability
   - HEART score components
   - TIMI risk if applicable

4. 📋 IMMEDIATE ACTIONS
   - Serial troponin timing
   - Additional testing needed
   - Cardiology consultation criteria

5. ⏰ TIME-SENSITIVE CONSIDERATIONS
   - Door-to-balloon implications
   - Reperfusion candidacy"""

    else:
        prompt = f"""Interpret {lab_type.upper()} Laboratory Results:

Results:
{results}

Clinical Context: {clinical_context}

Comprehensive Analysis:
1. 📊 INDIVIDUAL VALUE INTERPRETATION
   - Each result with reference range
   - Abnormality significance

2. 🔗 PATTERN ANALYSIS
   - Related abnormalities
   - Syndrome recognition

3. 🎯 CLINICAL CORRELATION
   - Likely diagnoses
   - Supporting/contradicting evidence

4. 🚨 CRITICAL FINDINGS
   - Values requiring immediate action
   - Urgent clinical needs

5. 📋 RECOMMENDATIONS
   - Follow-up testing
   - Monitoring frequency
   - Specialist referral if needed

6. 📚 EDUCATIONAL NOTES
   - Pathophysiology explanation
   - Clinical pearls"""

    console.print("\n[yellow]Interpreting laboratory results...[/yellow]\n")
    result = chat(prompt, SYSTEM_PROMPT)
    
    if any(word in result.lower() for word in ['critical', 'urgent', 'immediate', 'emergency']):
        display_critical("Critical values may be present - review carefully!")
    
    display_result("🧪 Laboratory Interpretation", result, "magenta")
