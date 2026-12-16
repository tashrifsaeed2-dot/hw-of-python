student_data = {
    "id1": {"name": "Ayaan", "class": "IX", "subject": "math, physics, coding"},
    "id2": {"name": "Zara", "class": "IX", "subject": "english, biology, math"},
    "id3": {"name": "Ayaan", "class": "IX", "subject": "math, physics, coding"},
    "id4": {"name": "Nadia", "class": "IX", "subject": "chemistry, math, english"}
}

print("--- Step 2: Original Student Records ---")
print(student_data)
print()

print("--- Step 3: Safe Record Lookup ---")
print("Searching for id1:", student_data.get("id1", "Not Found"))
print("Searching for id5:", student_data.get("id5", "Not Found"))
print()

student_data["id5"] = {
    "name": "Rohan",
    "class": "IX",
    "subject": "coding, ict, math"
}
print("--- Step 4: After Adding id5 ---")
print(student_data)
print()

student_data["id2"]["subject"] = "english, biology, coding"
print("--- Step 5: After Updating id2's Subjects ---")
print("Updated id2:", student_data["id2"])
print()

cleaned_data = {}
seen_records = []
duplicates_removed = 0

for student_id, details in student_data.items():
    record_combo = (details["name"], details["class"], details["subject"])
    
    if record_combo not in seen_records:
        seen_records.append(record_combo)
        cleaned_data[student_id] = details
    else:
        duplicates_removed += 1

student_data = cleaned_data
print("--- Step 6: After Removing Duplicates ---")
print(f"Duplicates removed: {duplicates_removed}")
print(student_data)
print()

print("--- Step 7: Removing id4 & Checking Count ---")
removed_student = student_data.pop("id4", "Student not found")
print("Removed record:", removed_student)
print("Total active students left:", len(student_data))
print()

print("==========================================")
print("      FINAL CLEANED STUDENT RECORDS       ")
print("==========================================")
for student_id, details in student_data.items():
    print(f"ID: {student_id.upper()} | Name: {details['name']} | Class: {details['class']} | Subjects: {details['subject']}")
print("==========================================")