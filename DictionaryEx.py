#Null_dictionary

inf ={}
inf["Name"] = "Tahreem Sana"
inf["Degree"] = "BSIT"
print(inf)

#Nestsed dictionaries
student = {
    "name": "Amna",
    "age": 20,
    "marks" :{
        "Math": 85,
        "Science": 90,
        "English": {
            "Grammar": 80,
            "Literature": 88
        }
    }
}
print(student)
print(student["marks"]) # {'Math': 85, 'Science': 90, 'English': {'Grammar': 80, 'Literature': 88}}
print(student["marks"]["English"]) # {'Grammar': 80, 'Literature': 88}
print(student["marks"]["English"]["Grammar"]) # 80

