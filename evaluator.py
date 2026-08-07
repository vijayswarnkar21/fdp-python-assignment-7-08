# ============================================================
#  FILE   : data_evaluation.py
#  OWNER  : Team Member B
#  TASK   : Evaluate the cleaned student records
#  HOW    : Member B downloads data_cleaning.py from the shared
#           folder (Google Drive / OneDrive) and keeps BOTH
#           files in the SAME folder, then runs this file.
# ============================================================

# ── Member B imports Member A's cleaned data ─────────────────────────────────
from clean import clean_records, raw_student_records

def evaluate_records(cleaned_data):
    """
    Evaluates cleaned student records:
      1. Determines Pass / Fail  (marks >= 40 → Pass)
      2. Adds 'pass' key to each record
      3. Prints a full summary report
    Returns the final evaluated dictionary.
    """

    evaluated = {}

    for sid, info in cleaned_data.items():
        is_pass = info["marks"] >= 40.0          # evaluation logic

        evaluated[sid] = {
            "name"  : info["name"],
            "marks" : info["marks"],
            "skill" : info["skills"],            # rename to match expected output
            "pass"  : is_pass,
        }

    return evaluated


def print_report(evaluated_data):
    """Prints a formatted summary report."""
    print("=" * 55)
    print("    Final Evaluated Student Records Report")
    print("=" * 55)

    total   = len(evaluated_data)
    passed  = sum(1 for s in evaluated_data.values() if s["pass"])
    failed  = total - passed

    for sid, info in sorted(evaluated_data.items()):
        status = "✅ PASS" if info["pass"] else "❌ FAIL"
        print(f"\n  Student ID : {sid}")
        print(f"  Name       : {info['name']}")
        print(f"  Marks      : {info['marks']}")
        print(f"  Skills     : {info['skill']}")
        print(f"  Result     : {status}")

    print("\n" + "─" * 55)
    print(f"  Total Students : {total}")
    print(f"  Passed         : {passed}")
    print(f"  Failed         : {failed}")
    print("=" * 55)

    print("\nFinal Dictionary (exact expected output):")
    print(evaluated_data)


# ── Main execution ────────────────────────────────────────────────────────────
if __name__ == "__main__":
    # Step 1: Get cleaned data from Member A's file
    cleaned = clean_records(raw_student_records)

    # Step 2: Evaluate (Member B's job)
    final   = evaluate_records(cleaned)

    # Step 3: Print the report
    print_report(final)