students = [
    {"name": "Tom", "country": "Croatia", "study": "computer science"},
    {"name": "Mia", "country": "Canada", "study": "biology"},
    {"name": "Luca", "country": "Italy", "study": "engineering"},
    {"name": "Ava", "country": "Japan", "study": "literature"},
    {"name": "Noah", "country": "Brazil", "study": "mathematics"},
    {"name": "Sofia", "country": "Spain", "study": "psychology"},
    {"name": "Ethan", "country": "Australia", "study": "physics"},
    {"name": "Amira", "country": "Egypt", "study": "economics"},
    {"name": "Oliver", "country": "Sweden", "study": "history"},
    {"name": "Priya", "country": "India", "study": "chemistry"},
]

for index, student in enumerate(students):
    print(
        f"id#: {index}: {student['name']} from {student['country']} studying {student['study']}."
    )
