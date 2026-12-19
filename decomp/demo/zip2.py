names = [
    "Tom",
    "Mia",
    "Luca",
    "Ava",
    "Noah",
    "Sofia",
    "Ethan",
    "Amira",
    "Oliver",
    "Priya",
]

countries = [
    "Croatia",
    "Canada",
    "Italy",
    "Japan",
    "Brazil",
    "Spain",
    "Australia",
    "Egypt",
    "Sweden",
    "India",
]

studies = [
    "computer science",
    "biology",
    "engineering",
    "literature",
    "mathematics",
    "psychology",
    "physics",
    "economics",
    "history",
    "chemistry",
]


students = []

for name, country, study in zip(names, countries, studies):
    students.append({"name": name, "country": country, "study": study})

from pprint import pprint

pprint(students)
