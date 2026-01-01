# 🏥 Multimodal Medical Diagnosis System

**Author: Pranay M.**

An AI-powered comprehensive diagnostic assistant that processes patient history, symptoms, lab results, and provides differential diagnosis using Llama AI.

## 🌟 Features

| Module | Description |
|--------|-------------|
| **Patient History Analyzer** | Comprehensive medical history analysis with risk factors |
| **Symptom Assessment Engine** | Systematic OPQRST-based symptom evaluation |
| **Lab Results Interpreter** | Clinical interpretation of CBC, CMP, lipids, cardiac markers |
| **Differential Diagnosis Generator** | AI-powered diagnostic reasoning with probabilities |
| **Treatment Recommendation System** | Evidence-based treatment planning |
| **Drug Interaction Checker** | Medication safety and interaction analysis |
| **Risk Assessment Calculator** | Cardiovascular, stroke, VTE, and other risk calculations |
| **Medical Report Generator** | SOAP notes, H&P, discharge summaries |
| **Clinical Decision Support** | Navigate diagnostic dilemmas and treatment choices |
| **Patient Education Content** | Create accessible health education materials |

## 🚀 Quick Start

### Prerequisites

1. **Install Ollama**
   ```bash
   curl -fsSL https://ollama.com/install.sh | sh
   ```

2. **Pull Llama Model**
   ```bash
   ollama pull llama3.2
   ```

3. **Start Ollama Server**
   ```bash
   ollama serve
   ```

### Installation

```bash
# Extract the project
unzip 01-medical-diagnosis-system.zip
cd 01-medical-diagnosis-system

# Install dependencies
pip install -r requirements.txt

# Run the application
python main.py
```

## 📋 Usage Examples

### Patient History Analysis
```
Select module: 1
Analysis mode: full-history
Enter: 65-year-old male with chest pain...
```

### Lab Interpretation
```
Select module: 3
Lab panel type: cmp
Enter results:
Sodium: 142 mEq/L
Potassium: 3.2 mEq/L
...
```

### Generate Differential Diagnosis
```
Select module: 4
Patient age: 55
Sex: female
Chief complaint: shortness of breath
Additional details: Started 3 days ago...
```

## ⚠️ Important Disclaimer

**This system is for educational purposes only.**

- Never replace professional medical judgment
- Always consult qualified healthcare professionals
- Do not use for actual patient care decisions
- Verify all recommendations against current guidelines

## 🔧 Configuration

Modify `modules/__init__.py` to change:
- Default model: `MODEL = "llama3.2"`
- System prompts for each module

## 📦 Project Structure

```
01-medical-diagnosis-system/
├── main.py                 # Main application entry
├── requirements.txt        # Python dependencies
├── README.md              # Documentation
└── modules/
    ├── __init__.py        # Base utilities
    ├── patient_history.py
    ├── symptom_assessment.py
    ├── lab_interpreter.py
    ├── differential_diagnosis.py
    ├── treatment_recommender.py
    ├── drug_interactions.py
    ├── risk_assessment.py
    ├── report_generator.py
    ├── clinical_decision.py
    └── patient_education.py
```

## 🤝 Contributing

Feel free to extend this project with:
- Additional diagnostic modules
- More specialized lab panels
- Integration with medical databases
- Enhanced risk calculators

## 📄 License

Educational use only. MIT License.

---
*Powered by Llama AI via Ollama*
