# Recruitment Candidate Screening Expert System 🚀

**Rule-based AI system for automated Data Analyst candidate evaluation**

[![Python](https://img.shields.io/badge/Python-3.8%2B-blue.svg)](https://www.python.org/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

## 🎯 **Project Overview**

A **rule-based expert system** designed for recruitment teams to screen Data Analyst candidates. The system evaluates candidates based on skills, experience, education, and certifications using transparent, auditable rules.

**Domain:** Human Resources → Recruitment → Data Analyst Role Screening  
**Assignment:** Decision Support Systems (PW25-DSC01) - Expert Systems Project

## ✨ **Key Features**

- **6 Priority-based Rules** covering Strong Match → Not a Match
- **Interactive CLI** with input validation and emoji-enhanced UX
- **Forward-chaining Inference Engine** (production-ready logic)
- **No external dependencies** - pure Python 3
- **Demo mode** for testing with sample candidates
- **Mac/Linux/Windows compatible**

## 📋 **Decision Criteria**

| Priority | Recommendation | Core Requirements |
|----------|----------------|-------------------|
| 1 | **Strong Match - Advanced** | Python/R + SQL + 3+ yrs + AWS/GCP cert |
| 1 | **Strong Match** | Python/R + SQL + 2+ yrs + Bachelor's+ |
| 2 | **Consider** | Python/R OR SQL + 1+ yrs + degree |
| 2 | **Consider - High Potential** | 1+ yrs + 3+ skills + degree |
| 3 | **Needs Development** | Degree + some skills/experience |
| 4 | **Not a Match** | Fallback |

## 🚀 **Quick Start**

### 1. Clone & Run

### 2. Interactive Mode

**Output:**

### 3. Demo Mode (Test Cases)

## 🛠 **System Architecture**


## 📊 **Sample Results**

| Candidate | Skills | Experience | Result |
|-----------|--------|------------|--------|
| Alice | Python, SQL, Tableau | 3 yrs | **Strong Match - Advanced** |
| Bob | Python, Excel | 1 yr | **Consider** |
| Carol | None | 0 yrs | **Not a Match** |

## 🎓 **Learning Outcomes**

- **Expert System Design**: Knowledge base + inference engine pattern
- **Rule Prioritization**: Conflict resolution in multi-rule systems
- **Domain Modeling**: Translating recruiter expertise into executable logic
- **CLI Development**: User-friendly terminal interfaces with validation

## 📤 **Assignment Submission**

✅ **Code**: `candidate_screening_expert_system.py`  
✅ **Domain**: Recruitment (Data Analyst screening)  
✅ **Technology**: Pure Python 3 (no dependencies)  
✅ **Demo**: Run `--demo` flag for test cases

## 🔮 **Future Enhancements**

- Flask/Django web interface
- Resume parsing (PDF → structured data)
- Multi-role support (ML Engineer, BI Analyst)
- Rule editor GUI
- Integration with ATS systems
