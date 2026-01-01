"""Module 10: Patient Education Content - Create accessible health education materials."""

from . import console, chat, get_multiline_input, display_result, Prompt

SYSTEM_PROMPT = """You are a patient education specialist. Your role is to:
1. Translate complex medical information into plain language
2. Create culturally sensitive and health-literate materials
3. Use teach-back friendly explanations
4. Address common misconceptions
5. Empower patients with actionable information

Write at 6th-8th grade reading level using everyday language."""

def run():
    console.print("[bold cyan]📚 Patient Education Content[/bold cyan]")
    console.print("[dim]Create accessible health education materials[/dim]\n")
    
    content_type = Prompt.ask(
        "[green]Content type[/green]",
        choices=["condition-overview", "medication-guide", "procedure-prep", "lifestyle", "q-and-a"],
        default="condition-overview"
    )
    
    reading_level = Prompt.ask(
        "[green]Reading level[/green]",
        choices=["simple", "moderate", "detailed"],
        default="simple"
    )
    
    if content_type == "condition-overview":
        condition = Prompt.ask("[green]Medical condition[/green]")
        
        prompt = f"""Create patient education about: {condition}
Reading level: {reading_level}

PATIENT EDUCATION: {condition.upper()}

📋 **WHAT IS {condition.upper()}?**
(Simple explanation without medical jargon)

🔍 **HOW DO I KNOW IF I HAVE IT?**
Common signs and symptoms:
• 
• 
• 

❓ **WHY DID THIS HAPPEN?**
Common causes explained simply

🩺 **HOW IS IT DIAGNOSED?**
Tests you might need:
• 
• 

💊 **HOW IS IT TREATED?**
Treatment options explained:
• 
• 

🏠 **WHAT CAN I DO AT HOME?**
Self-care tips:
• 
• 

⚠️ **WHEN SHOULD I CALL THE DOCTOR?**
Warning signs to watch for:
• 
• 

❤️ **LIVING WITH {condition.upper()}**
Long-term management tips

📞 **QUESTIONS TO ASK YOUR DOCTOR**
• 
• 
• 

**RESOURCES**
Where to learn more"""

    elif content_type == "medication-guide":
        medication = Prompt.ask("[green]Medication name[/green]")
        
        prompt = f"""Create patient medication guide for: {medication}
Reading level: {reading_level}

MEDICATION GUIDE: {medication.upper()}

💊 **WHAT IS THIS MEDICINE FOR?**
(Simple explanation)

⏰ **HOW DO I TAKE IT?**
• When to take it:
• How to take it:
• With or without food:

📏 **HOW MUCH DO I TAKE?**
(Typical dosing - remind to follow doctor's orders)

⏳ **HOW LONG DO I TAKE IT?**

🚫 **WHAT SHOULD I AVOID?**
• Foods:
• Other medicines:
• Activities:

⚠️ **COMMON SIDE EFFECTS**
What to expect:
• 
• 
(Usually goes away after...)

🚨 **SERIOUS SIDE EFFECTS - CALL DOCTOR IF:**
• 
• 

📦 **HOW TO STORE IT**

❌ **DO NOT TAKE IF...**
Contraindications in plain language

💡 **HELPFUL TIPS**
• 
• 

❓ **COMMON QUESTIONS**
Q: What if I miss a dose?
A: 

Q: Can I stop taking it when I feel better?
A: """

    elif content_type == "procedure-prep":
        procedure = Prompt.ask("[green]Procedure name[/green]")
        
        prompt = f"""Create patient preparation guide for: {procedure}
Reading level: {reading_level}

PREPARING FOR YOUR {procedure.upper()}

📅 **BEFORE YOUR PROCEDURE**

1 Week Before:
• 
• 

1 Day Before:
• 
• 

Day of Procedure:
• 
• 

🍽️ **EATING AND DRINKING**
• When to stop eating:
• When to stop drinking:
• 

💊 **YOUR MEDICINES**
• Which to take:
• Which to stop:
• 

👕 **WHAT TO WEAR/BRING**
• 
• 
• 

🏥 **WHAT TO EXPECT**

When You Arrive:
• 

During the Procedure:
• 

After the Procedure:
• 

🏠 **GOING HOME**
• You will need someone to drive you: Yes/No
• Recovery time:
• When you can eat:
• Activity restrictions:

⚠️ **CALL US RIGHT AWAY IF:**
• 
• 

📞 **CONTACT INFORMATION**
Questions? Call: ___________"""

    elif content_type == "lifestyle":
        topic = Prompt.ask("[green]Lifestyle topic[/green]",
                         choices=["diet", "exercise", "sleep", "stress", "smoking", "alcohol"],
                         default="diet")
        condition = Prompt.ask("[green]Related condition (optional)[/green]", default="general health")
        
        prompt = f"""Create lifestyle education about {topic} for {condition}:
Reading level: {reading_level}

HEALTHY {topic.upper()} GUIDE

🎯 **WHY THIS MATTERS**
How {topic} affects your {condition}

✅ **WHAT TO DO**
Simple steps:
1. 
2. 
3. 
4. 
5. 

❌ **WHAT TO AVOID**
• 
• 
• 

📊 **YOUR GOALS**
• Daily goal:
• Weekly goal:

📅 **GETTING STARTED**
Week 1:
Week 2:
Week 3:
Week 4:

💡 **HELPFUL TIPS**
• 
• 
• 

🚧 **COMMON CHALLENGES**
Challenge: 
Solution: 

Challenge: 
Solution: 

📈 **TRACKING YOUR PROGRESS**
How to know if it's working

🎉 **CELEBRATE SUCCESS**
Small wins matter!

📚 **RESOURCES**
• 
• """

    else:  # q-and-a
        topic = Prompt.ask("[green]Topic for Q&A[/green]")
        
        prompt = f"""Create patient Q&A about: {topic}
Reading level: {reading_level}

COMMON QUESTIONS ABOUT {topic.upper()}

**Q: What is {topic}?**
A: (Simple answer)

**Q: What causes it?**
A: 

**Q: Is it serious?**
A: 

**Q: How is it diagnosed?**
A: 

**Q: What are the treatment options?**
A: 

**Q: How long does treatment take?**
A: 

**Q: Are there side effects from treatment?**
A: 

**Q: What can I do to help myself?**
A: 

**Q: Will it come back?**
A: 

**Q: Is it contagious?**
A: 

**Q: Can I prevent it?**
A: 

**Q: When should I see a doctor?**
A: 

**Q: What questions should I ask my doctor?**
A: 
• 
• 
• 

**MYTH VS. FACT**
Myth: 
Fact: 

Myth: 
Fact: 

**REMEMBER**
Key takeaways:
• 
• 
• """

    console.print("\n[yellow]Creating patient education content...[/yellow]\n")
    result = chat(prompt, SYSTEM_PROMPT)
    display_result("📚 Patient Education Material", result, "blue")
