#!/usr/bin/env python3
"""
Rule-Based Expert System for Recruitment Candidate Screening
Domain: Data Analyst Role Screening
Author: Data Science Student
Date: November 2025

Usage: python3 candidate_screening_expert_system.py
"""

# ============================================================================
# KNOWLEDGE BASE: Recruitment Rules for Data Analyst Role
# ============================================================================

CANDIDATE_RULES = [
    {
        "name": "Strong Match",
        "priority": 1,
        "conditions": lambda c: (
            ("Python" in c["skills"] or "R" in c["skills"]) and
            "SQL" in c["skills"] and
            c["years_experience"] >= 2 and
            c["education"] in ["Bachelor's", "Master's", "PhD"]
        ),
        "explanation": "Candidate meets all core requirements: programming language, SQL expertise, relevant experience (2+ years), and higher education."
    },
    {
        "name": "Strong Match - Advanced",
        "priority": 1,
        "conditions": lambda c: (
            ("Python" in c["skills"] or "R" in c["skills"]) and
            "SQL" in c["skills"] and
            c["years_experience"] >= 3 and
            any(cert in c["certifications"] for cert in ["GCP", "AWS", "Azure", "Tableau", "Power BI"])
        ),
        "explanation": "Excellent candidate with strong technical foundation and industry-recognized cloud or BI certifications. Highly recommended for immediate hire."
    },
    {
        "name": "Consider",
        "priority": 2,
        "conditions": lambda c: (
            (("Python" in c["skills"] or "R" in c["skills"]) or "SQL" in c["skills"]) and
            c["years_experience"] >= 1 and
            c["education"] in ["Bachelor's", "Master's", "PhD"]
        ),
        "explanation": "Candidate demonstrates potential with some core skills and relevant background. Worth interviewing; may require onboarding in specific areas."
    },
    {
        "name": "Consider - High Potential",
        "priority": 2,
        "conditions": lambda c: (
            c["years_experience"] >= 1 and
            len(c["skills"]) >= 3 and
            c["education"] in ["Bachelor's", "Master's", "PhD"]
        ),
        "explanation": "Strong diverse skill set and educational background suggest high learning potential. Consider for junior roles or training-focused positions."
    },
    {
        "name": "Needs Development",
        "priority": 3,
        "conditions": lambda c: (
            c["education"] in ["Bachelor's", "Master's", "PhD"] and
            (c["years_experience"] > 0 or len(c["skills"]) > 0)
        ),
        "explanation": "Candidate shows initiative and education but currently lacks key technical requirements. Recommend for internship, bootcamp, or entry-level role with mentorship."
    },
    {
        "name": "Not a Match",
        "priority": 4,
        "conditions": lambda c: True,
        "explanation": "Candidate does not meet minimum qualifications for this Data Analyst role. Consider suggesting related training or alternative positions."
    }
]

# ============================================================================
# INFERENCE ENGINE
# ============================================================================

def screen_candidate(candidate):
    """
    Evaluates a candidate profile against the knowledge base.
    Applies rules in priority order and returns the best match.
    
    Args:
        candidate (dict): Dictionary with keys: name, years_experience, education, skills, certifications
    
    Returns:
        dict: The matched rule with name, explanation, and priority
    """
    matched_rules = []
    
    for rule in CANDIDATE_RULES:
        try:
            if rule["conditions"](candidate):
                matched_rules.append(rule)
        except Exception as e:
            print(f"[ERROR] Evaluating rule '{rule['name']}': {e}")
    
    # Sort by priority (lower number = higher priority)
    if matched_rules:
        matched_rules.sort(key=lambda x: x["priority"])
        return matched_rules[0]
    
    return CANDIDATE_RULES[-1]  # Return "Not a Match" as fallback

# ============================================================================
# CLI USER INTERFACE
# ============================================================================

def get_candidate_input():
    """
    Collects candidate information interactively via CLI.
    Validates input and handles edge cases.
    
    Returns:
        dict: Candidate profile dictionary
    """
    print("\n" + "="*75)
    print("   RECRUITMENT CANDIDATE SCREENING EXPERT SYSTEM")
    print("   Data Analyst Role Evaluation")
    print("="*75 + "\n")
    
    # Candidate name
    name = input("📝 Candidate Name: ").strip()
    if not name:
        name = "Unknown"
    
    # Years of experience
    while True:
        try:
            years = int(input("📅 Years of Professional Experience: "))
            if years < 0:
                print("   ⚠️  Please enter a non-negative number.")
                continue
            break
        except ValueError:
            print("   ⚠️  Please enter a valid number.")
    
    # Education level
    print("\n📚 Education Level (choose one):")
    print("   1. High School")
    print("   2. Bachelor's")
    print("   3. Master's")
    print("   4. PhD")
    
    education_map = {"1": "High School", "2": "Bachelor's", "3": "Master's", "4": "PhD"}
    while True:
        edu_choice = input("   Enter choice (1-4): ").strip()
        if edu_choice in education_map:
            education = education_map[edu_choice]
            break
        print("   ⚠️  Please enter a valid choice (1-4).")
    
    # Technical skills
    print("\n💻 Technical Skills (comma-separated):")
    print("   Examples: Python, R, SQL, Tableau, Power BI, Excel, Scala, Java, Spark, etc.")
    skills_input = input("   Enter skills: ").strip()
    skills = [s.strip() for s in skills_input.split(",") if s.strip()]
    if not skills:
        skills = []
    
    # Certifications
    print("\n🏅 Certifications (comma-separated, or press Enter to skip):")
    print("   Examples: GCP, AWS, Azure, Tableau, Power BI, etc.")
    certs_input = input("   Enter certifications: ").strip()
    certifications = [c.strip() for c in certs_input.split(",") if c.strip()]
    
    candidate = {
        "name": name,
        "years_experience": years,
        "education": education,
        "skills": skills,
        "certifications": certifications
    }
    
    return candidate

def display_result(candidate, result):
    """
    Displays the screening result in a formatted, user-friendly manner.
    
    Args:
        candidate (dict): Evaluated candidate profile
        result (dict): Matched rule from knowledge base
    """
    print("\n" + "="*75)
    print("   SCREENING RESULT")
    print("="*75)
    print(f"\n👤 Candidate: {candidate['name']}")
    print(f"📅 Experience: {candidate['years_experience']} years")
    print(f"📚 Education: {candidate['education']}")
    print(f"💻 Skills: {', '.join(candidate['skills']) if candidate['skills'] else 'None listed'}")
    print(f"🏅 Certifications: {', '.join(candidate['certifications']) if candidate['certifications'] else 'None'}")
    
    print(f"\n{'─'*75}")
    print(f"✅ RECOMMENDATION: {result['name'].upper()}")
    print(f"{'─'*75}")
    print(f"\n📋 Reasoning:\n{result['explanation']}")
    print("\n" + "="*75 + "\n")

def run_system():
    """
    Main event loop for the screening system.
    Allows screening multiple candidates and graceful exit.
    """
    print("\n🎯 Welcome to the Recruitment Candidate Screening Expert System")
    print("   This system screens candidates for Data Analyst roles using rule-based logic.\n")
    
    screening_count = 0
    
    while True:
        try:
            candidate = get_candidate_input()
            result = screen_candidate(candidate)
            display_result(candidate, result)
            screening_count += 1
            
            again = input("🔄 Screen another candidate? (yes/no): ").strip().lower()
            if again not in ["yes", "y"]:
                print(f"\n✨ Screened {screening_count} candidate(s). Thank you for using the Expert System! 👋\n")
                break
        
        except KeyboardInterrupt:
            print("\n\n⛔ System interrupted. Exiting gracefully. Goodbye! 👋\n")
            break
        except Exception as e:
            print(f"\n❌ An unexpected error occurred: {e}")
            print("   Please try again.\n")

# ============================================================================
# EXAMPLE CANDIDATES FOR TESTING
# ============================================================================

def run_demo():
    """
    Runs demo screening on predefined candidates for testing.
    """
    test_candidates = [
        {
            "name": "Alice Kumar",
            "years_experience": 3,
            "education": "Master's",
            "skills": ["Python", "SQL", "Tableau", "Apache Spark"],
            "certifications": ["AWS"]
        },
        {
            "name": "Bob Chen",
            "years_experience": 1,
            "education": "Bachelor's",
            "skills": ["Python", "Excel"],
            "certifications": []
        },
        {
            "name": "Carol Davis",
            "years_experience": 0,
            "education": "High School",
            "skills": [],
            "certifications": []
        }
    ]
    
    print("\n" + "="*75)
    print("   DEMO MODE: Testing Expert System on Sample Candidates")
    print("="*75 + "\n")
    
    for candidate in test_candidates:
        result = screen_candidate(candidate)
        display_result(candidate, result)

# ============================================================================
# MAIN ENTRY POINT
# ============================================================================

if __name__ == "__main__":
    import sys
    
    # Check for demo flag
    if len(sys.argv) > 1 and sys.argv[1] == "--demo":
        run_demo()
    else:
        run_system()
