def datacleaner(raw_student_records):
    finalResult = {}
    uniqueIds = set()
    for record in raw_student_records:
        if record["id"] not in uniqueIds:
            uniqueIds.add(record["id"])
            obj = {
                "marks": float(record["marks"]),
                "name": record["name"].title(),
                "skills": set(record["skills"])
            }
            finalResult[int(record["id"])] = obj
        
        return finalResult   
