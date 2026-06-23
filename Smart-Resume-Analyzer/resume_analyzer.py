skills = {
    "python": 10,
    "java": 10,
    "sql": 10,
    "machine learning": 15,
    "artificial intelligence": 15,
    "aws": 10,
    "docker": 10,
    "git": 10,
    "kubernetes": 10
"tensorflow": 10,
"pytorch": 10,
}

resume = input("Paste Resume Text:\n").lower()

score = 0
found = []
missing = []

for skill, points in skills.items():
    if skill in resume:
        found.append(skill)
        score += points
    else:
        missing.append(skill)

print("\n===== ANALYSIS REPORT =====")

print("\nSkills Found:")
for skill in found:
    print("✓", skill)

print("\nMissing Skills:")
for skill in missing:
    print("✗", skill)

print("\nResume Score:", score, "/ 100")

if score >= 70:
    print("Excellent Resume")
elif score >= 40:
    print("Good Resume")
else:
    print("Needs Improvement")
