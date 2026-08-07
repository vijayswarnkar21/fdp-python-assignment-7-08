from typing import evaluate_forward_ref
from clean import clean_data
from evalute import evaluateResult

raw_student_records = [
    {"id": "101", "name": "vijay", "marks": "85.5", "skills": ["Python", "Git", "Python"]},
    {"id": "102", "name": "ANITA", "marks": "92", "skills": ["Java", "SQL"]},
    {"id": "101", "name": "Vijay", "marks": "85.5", "skills": ["Python", "Git", "Python"]},
    {"id": "103", "name": "rahul", "marks": "78.0", "skills": ["Git", "C++", "Git"]},
]

  
cleaneddata = clean_data(raw_student_records)

evaluateResult(cleaneddata)

print(cleaneddata)           
