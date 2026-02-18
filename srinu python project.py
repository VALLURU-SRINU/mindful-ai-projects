import csv

# -------------------------------
# SAMPLE APPLICATION DATA
# -------------------------------
applications = [
    {
        "id": 1,
        "name": "Rahul Sharma",
        "email": "rahul@gmail.com",
        "phone": "9876543210",
        "college": "ABC College",
        "skills": ["Python", "SQL", "Excel"],
        "preferred_role": "Data Analyst",
        "availability": "2026-03-01"
    },
    {
        "id": 2,
        "name": "Sneha Iyer",
        "email": "sneha@gmail.com",
        "phone": "9123456780",
        "college": "XYZ College",
        "skills": ["HTML", "CSS", "JavaScript"],
        "preferred_role": "Web Developer",
        "availability": ""
    },
    {
        "id": 3,
        "name": "Vikram Patel",
        "email": "vikram@gmail.com",
        "phone": "9000011111",
        "college": "ABC College",
        "skills": ["Python", "Machine Learning", "Deep Learning"],
        "preferred_role": "ML Engineer",
        "availability": "2026-02-25"
    },
    {
        "id": 4,
        "name": "Rahul Duplicate",
        "email": "rahul@gmail.com",
        "phone": "9876543210",
        "college": "ABC College",
        "skills": ["Python", "SQL"],
        "preferred_role": "Data Analyst",
        "availability": "2026-03-01"
    },
    {
        "id": 5,
        "name": "Meera Nair",
        "email": "meera@gmail.com",
        "phone": "",
        "college": "PQR College",
        "skills": [],
        "preferred_role": "Web Developer",
        "availability": "2026-03-10"
    }
]

# -------------------------------
# REQUIRED SKILLS FOR EACH ROLE
# -------------------------------
role_requirements = {
    "Data Analyst": ["Python", "SQL", "Excel"],
    "Web Developer": ["HTML", "CSS", "JavaScript"],
    "ML Engineer": ["Python", "Machine Learning", "Deep Learning"]
}

# -------------------------------
# 1) CHECK INCOMPLETE APPLICATIONS
# -------------------------------
def find_incomplete(apps):
    incomplete = []
    for app in apps:
        if (not app["name"] or not app["email"] or not app["phone"]
                or not app["college"] or not app["skills"]
                or not app["preferred_role"] or not app["availability"]):
            incomplete.append(app)
    return incomplete

# -------------------------------
# 2) CHECK DUPLICATE APPLICATIONS
# -------------------------------
def find_duplicates(apps):
    seen_emails = set()
    seen_phones = set()
    duplicates = []

    for app in apps:
        email = app["email"]
        phone = app["phone"]

        if email in seen_emails or phone in seen_phones:
            duplicates.append(app)
        else:
            seen_emails.add(email)
            seen_phones.add(phone)

    return duplicates

# -------------------------------
# 3) ORGANIZE APPLICATIONS BY ROLE
# -------------------------------
def organize_by_role(apps):
    role_dict = {}
    for app in apps:
        role = app["preferred_role"]
        if role not in role_dict:
            role_dict[role] = []
        role_dict[role].append(app)
    return role_dict

# -------------------------------
# 4) ORGANIZE APPLICATIONS BY COLLEGE
# -------------------------------
def organize_by_college(apps):
    college_dict = {}
    for app in apps:
        college = app["college"]
        if college not in college_dict:
            college_dict[college] = []
        college_dict[college].append(app)
    return college_dict

# -------------------------------
# 5) SKILL MATCH SCORE FUNCTION
# -------------------------------
def calculate_score(candidate_skills, required_skills):
    candidate_skills = [s.lower() for s in candidate_skills]
    required_skills = [s.lower() for s in required_skills]

    matched = 0
    for skill in required_skills:
        if skill in candidate_skills:
            matched += 1

    score = (matched / len(required_skills)) * 100
    return score

# -------------------------------
# 6) SHORTLIST CANDIDATES
# -------------------------------
def shortlist_candidates(apps, threshold=60):
    shortlisted = []

    for app in apps:
        role = app["preferred_role"]

        # Only shortlist if role exists in requirements
        if role in role_requirements:
            required_skills = role_requirements[role]
            score = calculate_score(app["skills"], required_skills)

            if score >= threshold:
                shortlisted.append({
                    "name": app["name"],
                    "email": app["email"],
                    "phone": app["phone"],
                    "college": app["college"],
                    "preferred_role": role,
                    "score": score,
                    "availability": app["availability"]
                })

    # Sort by score high to low
    shortlisted.sort(key=lambda x: x["score"], reverse=True)
    return shortlisted

# -------------------------------
# 7) SAVE SHORTLIST TO CSV FILE
# -------------------------------
def save_shortlist_to_csv(shortlist, filename="shortlisted_candidates.csv"):
    with open(filename, mode="w", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=shortlist[0].keys())
        writer.writeheader()
        writer.writerows(shortlist)

    print(f"\n📁 Shortlist saved successfully as: {filename}")

# -------------------------------
# MAIN PROGRAM
# -------------------------------
print("\n==============================")
print("INTERNSHIP APPLICATION SYSTEM")
print("==============================")

print(f"\n✅ Total Applications Received: {len(applications)}")

# Step 1: Find incomplete applications
incomplete_apps = find_incomplete(applications)
print(f"\n❌ Incomplete Applications Found: {len(incomplete_apps)}")
for app in incomplete_apps:
    print(f" - ID {app['id']} | {app['name']} | {app['email']}")

# Step 2: Find duplicates
duplicate_apps = find_duplicates(applications)
print(f"\n⚠ Duplicate Applications Found: {len(duplicate_apps)}")
for app in duplicate_apps:
    print(f" - ID {app['id']} | {app['name']} | {app['email']}")

# Step 3: Organize applications
role_wise = organize_by_role(applications)
college_wise = organize_by_college(applications)

print("\n📌 Applications Organized Role-wise:")
for role, apps in role_wise.items():
    print(f" - {role}: {len(apps)} applications")

print("\n📌 Applications Organized College-wise:")
for college, apps in college_wise.items():
    print(f" - {college}: {len(apps)} applications")

# Step 4: Shortlist candidates
shortlisted = shortlist_candidates(applications, threshold=60)
print(f"\n⭐ Shortlisted Candidates: {len(shortlisted)}")
for s in shortlisted:
    print(f" - {s['name']} | {s['preferred_role']} | Score: {s['score']}%")

# Step 5: Save shortlist to CSV
if shortlisted:
    save_shortlist_to_csv(shortlisted)
else:
    print("\n❌ No candidates shortlisted.")
