import sys
import re

known_skills = [
    "python", "java", "javascript", "sql", "c++", "r",
    "git", "docker", "aws", "linux", "bash",
    "flask", "react", "pytest", "postgresql", "mysql",
    "html", "css",
]

if len(sys.argv) < 2:
    sys.exit("Too few command-line arguments")
elif len(sys.argv) > 2:
    sys.exit("Too many command-line arguments")

try:
    with open(sys.argv[1]) as file:
        contents = file.read()
except FileNotFoundError:
    sys.exit("File does not exist")
except IsADirectoryError:
    sys.exit("Please provide a file, not a directory")

contents = contents.lower()
    

def skills_search(word):
    lines = contents.splitlines()
    for line in lines:
        if line.startswith(word):
            return (line)
            
print (contents)

result=skills_search("skills:") 
result_removed = result.removeprefix("skills:")

result_split = result_removed.split(",")

cleaned =[]

for skill in result_split:
    clean_skill = skill.strip().lower()
    if clean_skill not in cleaned:
        cleaned.append(clean_skill)

#print (cleaned)

found = []

for skill in known_skills:
    if re.search(r"(?<!\w)" + re.escape(skill) + r"(?!\w)", contents):
        found.append(skill)

print(found)






