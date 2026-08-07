def evaluation(cleanedData):
    for sid, record in cleanedData.items():
        record["pass"] = record["marks"] > 85
    return record    
