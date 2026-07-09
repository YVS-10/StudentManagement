def StudentEntry(item)->dict:
    return ({
        "id": str(item["_id"]),
        "name": item["name"],
        "age": int(item["age"]),
        "branch": item["branch"],
        "semester": item["semester"],
        "CGPA": float(item["CGPA"]),
    })

def StudentList(items)->list:
    return[StudentEntry(item) for item in items]
