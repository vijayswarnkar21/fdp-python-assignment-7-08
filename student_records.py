raw_student_records = [
    {"id": "101", "name": "vijay",  "marks": "85.5", "skills": ["Python", "Git", "Python"]},
    {"id": "102", "name": "ANITA",  "marks": "92",   "skills": ["Java", "SQL"]},
    {"id": "101", "name": "Vijay",  "marks": "85.5", "skills": ["Python", "Git"]},
    {"id": "103", "name": "rahul",  "marks": "78.0", "skills": ["Git", "C++", "Git"]},
]

# ---------------------------------------------------------------------------
# Transform raw_student_records into the required clean dictionary
# ---------------------------------------------------------------------------
cleaned_students = {}

for record in raw_student_records:
    student_id = int(record["id"])           # str  → int
    name       = record["name"].title()      # any case → Title Case
    marks      = float(record["marks"])      # str  → float
    skills     = set(record["skills"])       # list (with duplicates) → set
    passed     = marks >= 40                 # pass/fail rule

    if student_id not in cleaned_students:
        # First time we see this id – store it
        cleaned_students[student_id] = {
            "name"  : name,
            "marks" : marks,
            "skill" : skills,
            "pass"  : passed,
        }
    else:
        # Duplicate id – merge skills (union) and keep the rest as-is
        cleaned_students[student_id]["skill"] |= skills

# ---------------------------------------------------------------------------
# Display result
# ---------------------------------------------------------------------------
for sid, info in cleaned_students.items():
    print(f"{sid}: {info}")
