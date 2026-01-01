"""Module 8: Medical Report Generator - Comprehensive clinical documentation."""

from . import console, chat, get_multiline_input, display_result, Prompt
from datetime import datetime

SYSTEM_PROMPT = """You are a medical documentation specialist. Your expertise includes:
1. Creating clear, comprehensive medical reports
2. Using proper medical terminology and abbreviations
3. Structuring reports for different purposes (clinical, legal, insurance)
4. Including all relevant positive and negative findings
5. Following SOAP and other documentation standards

Ensure documentation is thorough, accurate, and professionally formatted."""

def run():
    console.print("[bold cyan]📝 Medical Report Generator[/bold cyan]")
    console.print("[dim]Generate comprehensive clinical documentation[/dim]\n")
    
    report_type = Prompt.ask(
        "[green]Report type[/green]",
        choices=["soap-note", "h-and-p", "discharge", "consultation", "progress", "procedure"],
        default="soap-note"
    )
    
    console.print(f"\n[yellow]Enter clinical information for {report_type}:[/yellow]")
    clinical_info = get_multiline_input()
    
    if report_type == "soap-note":
        prompt = f"""Generate a SOAP note:

Clinical Information:
{clinical_info}

Date: {datetime.now().strftime('%Y-%m-%d')}

SOAP NOTE:

**SUBJECTIVE:**
- Chief Complaint
- History of Present Illness
- Review of Systems
- Relevant PMH/PSH/Medications/Allergies

**OBJECTIVE:**
- Vital Signs
- Physical Examination (organized by system)
- Laboratory/Imaging Results

**ASSESSMENT:**
- Primary Diagnosis with ICD-10 code
- Secondary Diagnoses
- Clinical reasoning

**PLAN:**
- Diagnostic workup
- Treatments ordered
- Patient education
- Follow-up plan
- Disposition"""

    elif report_type == "h-and-p":
        prompt = f"""Generate a History and Physical:

Clinical Information:
{clinical_info}

HISTORY AND PHYSICAL EXAMINATION
Date: {datetime.now().strftime('%Y-%m-%d')}

**PATIENT INFORMATION**

**CHIEF COMPLAINT**

**HISTORY OF PRESENT ILLNESS**
(Detailed narrative)

**PAST MEDICAL HISTORY**

**PAST SURGICAL HISTORY**

**MEDICATIONS**

**ALLERGIES**

**FAMILY HISTORY**

**SOCIAL HISTORY**

**REVIEW OF SYSTEMS**
- Constitutional:
- HEENT:
- Cardiovascular:
- Respiratory:
- Gastrointestinal:
- Genitourinary:
- Musculoskeletal:
- Neurological:
- Psychiatric:
- Integumentary:

**PHYSICAL EXAMINATION**
- Vital Signs:
- General:
- HEENT:
- Neck:
- Cardiovascular:
- Lungs:
- Abdomen:
- Extremities:
- Neurological:
- Skin:

**LABORATORY DATA**

**IMAGING**

**ASSESSMENT**

**PLAN**"""

    elif report_type == "discharge":
        prompt = f"""Generate a Discharge Summary:

Clinical Information:
{clinical_info}

DISCHARGE SUMMARY
Date: {datetime.now().strftime('%Y-%m-%d')}

**PATIENT**

**ADMISSION DATE / DISCHARGE DATE**

**ADMITTING DIAGNOSIS**

**DISCHARGE DIAGNOSES**
1. Primary:
2. Secondary:

**CONSULTATIONS**

**PROCEDURES PERFORMED**

**HOSPITAL COURSE**
(Detailed narrative by problem)

**CONDITION AT DISCHARGE**

**DISCHARGE MEDICATIONS**
(Include dose, route, frequency, duration)

**DISCHARGE INSTRUCTIONS**
- Activity:
- Diet:
- Wound care:
- Warning signs to return:

**FOLLOW-UP APPOINTMENTS**

**PENDING RESULTS**

**PROGNOSIS**"""

    elif report_type == "consultation":
        prompt = f"""Generate a Consultation Report:

Clinical Information:
{clinical_info}

CONSULTATION REPORT
Date: {datetime.now().strftime('%Y-%m-%d')}

**REQUESTING SERVICE**

**REASON FOR CONSULTATION**

**HISTORY OF PRESENT ILLNESS**

**RELEVANT PAST HISTORY**

**CURRENT MEDICATIONS**

**ALLERGIES**

**REVIEW OF SYSTEMS**

**PHYSICAL EXAMINATION**

**LABORATORY/IMAGING REVIEW**

**ASSESSMENT**

**RECOMMENDATIONS**
1.
2.
3.

**DISCUSSION**
(Clinical reasoning)

Thank you for this consultation. We will follow along during admission.

Consultant Signature: _______________"""

    elif report_type == "progress":
        prompt = f"""Generate a Progress Note:

Clinical Information:
{clinical_info}

PROGRESS NOTE
Date: {datetime.now().strftime('%Y-%m-%d')}

**SUBJECTIVE**
- How patient feels today
- New symptoms/complaints
- Response to treatment

**OBJECTIVE**
- Vital signs trend
- Physical exam changes
- New lab/imaging results

**ASSESSMENT**
Problem List with status:
1. Problem #1 - Improving/Stable/Worsening
2. Problem #2 - Improving/Stable/Worsening

**PLAN**
For each problem:
- Diagnostic:
- Therapeutic:
- Patient education:

**DISPOSITION**
- Estimated discharge date
- Barriers to discharge"""

    else:  # procedure
        procedure_name = Prompt.ask("[green]Procedure name[/green]")
        prompt = f"""Generate a Procedure Note:

Procedure: {procedure_name}
Clinical Information:
{clinical_info}

PROCEDURE NOTE
Date: {datetime.now().strftime('%Y-%m-%d')}

**PROCEDURE:** {procedure_name}

**INDICATION**

**CONSENT**
Informed consent obtained. Risks, benefits, and alternatives discussed.

**PREPROCEDURE DIAGNOSIS**

**POSTPROCEDURE DIAGNOSIS**

**PERSONNEL**
- Attending:
- Assistants:

**ANESTHESIA**

**SPECIMEN**

**ESTIMATED BLOOD LOSS**

**COMPLICATIONS**

**PROCEDURE DESCRIPTION**
(Step-by-step narrative)

**FINDINGS**

**POSTPROCEDURE PLAN**

**DISPOSITION**

Attending Signature: _______________"""

    console.print("\n[yellow]Generating medical report...[/yellow]\n")
    result = chat(prompt, SYSTEM_PROMPT)
    display_result("📝 Medical Report", result, "cyan")
