
raw_student_records = [
    {"id": "101", "name": "vijay",  "marks": "85.5", "skills": ["Python", "Git", "Python"]},
    {"id": "102", "name": "ANITA",  "marks": "92",   "skills": ["Java", "SQL"]},
    {"id": "101", "name": "Vijay",  "marks": "85.5", "skills": ["Python", "Git"]},
    {"id": "103", "name": "rahul",  "marks": "78.0", "skills": ["Git", "C++", "Git"]},
]
 
def clean_records(raw_data):
    """
    Cleans raw student records:
      1. Removes duplicate IDs  (keeps last occurrence)
      2. Converts id     → int
      3. Normalizes name → Proper Case
      4. Converts marks  → float
      5. Removes duplicate skills using set()
    Returns a dict keyed by integer student ID.
    """
 
    # ── 1. Remove duplicate entries (keep last occurrence per ID) ────────────
    unique = {}
    for record in raw_data:
        unique[record["id"]] = record   # same ID? newer record wins
 
    # ── 2. Clean each field ──────────────────────────────────────────────────
    cleaned = {}
    for sid, record in unique.items():
        clean_id     = int(sid)                         # "101" → 101
        clean_name   = record["name"].strip().capitalize()  # "vijay" → "Vijay"
        clean_marks  = float(record["marks"])           # "85.5" → 85.5
        clean_skills = set(record["skills"])            # removes duplicates
 
        cleaned[clean_id] = {
            "name"  : clean_name,
            "marks" : clean_marks,
            "skills": clean_skills,
        }
 
    return cleaned
 
 
# ── Run standalone test (Member A can verify their own work) ─────────────────
if __name__ == "__main__":
    result = clean_records(raw_student_records)
    print("=== [Member A] Cleaned Data Preview ===")
    for sid, info in sorted(result.items()):
        print(f"  ID {sid}: {info}")
