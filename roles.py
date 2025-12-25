INTERVIEW_ROLES = {
    "software engineer": {
        "keywords": ["OOP", "DSA", "algorithms", "complexity", "systems", "API"],
        "difficulty": "medium"
    },
    "python developer": {
        "keywords": ["python", "flask", "django", "pandas", "async", "OOP"],
        "difficulty": "easy"
    },
    "data analyst": {
        "keywords": ["sql", "excel", "powerbi", "pandas", "visualisation"],
        "difficulty": "medium"
    },
    "machine learning engineer": {
        "keywords": ["model training", "python", "sklearn", "regression", "neural networks"],
        "difficulty": "hard"
    },
    "cybersecurity analyst": {
        "keywords": ["owasp", "threats", "network security", "risk analysis", "mitigation"],
        "difficulty": "medium"
    },
    "cloud engineer": {
        "keywords": ["aws", "docker", "kubernetes", "architecture", "load balancing"],
        "difficulty": "hard"
    },
    "product manager": {
        "keywords": ["roadmap", "users", "metrics", "prioritization", "stakeholders"],
        "difficulty": "easy"
    }
}


def choose_role():
    print("\nWelcome to the AI Interview Coach!")
    print("Choose a role to begin your mock interview:\n")

    roles = list(INTERVIEW_ROLES.keys())

    for i, r in enumerate(roles, start=1):
        print(f"{i}. {r.title()}")

    choice = int(input("\nEnter the number of the role: "))
    role = roles[choice - 1]

    print(f"\nYou selected: {role.title()}")
    return role, INTERVIEW_ROLES[role]
