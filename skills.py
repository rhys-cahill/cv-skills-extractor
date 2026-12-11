import sys
import re

#use a list of known skills that are required in the industry

known_skills = [
    "python", "java", "javascript", "sql", "c++", "r",
    "git", "docker", "aws", "linux", "bash",
    "flask", "react", "pytest", "postgresql", "mysql",
    "html", "css",
]
#main function for ensuring the programme
def main():
    
    
#ensurers that the user has provided the correct number of command-line arguments

    if len(sys.argv) < 2:
        sys.exit("Too few command-line arguments")
    elif len(sys.argv) > 2:
        sys.exit("Too many command-line arguments")
        
#opens and reads the file and ensures the file exists and is not a directory

    try:
        with open(sys.argv[1]) as file:
            contents = file.read()
    except FileNotFoundError:
        sys.exit("File does not exist")
    except IsADirectoryError:
        sys.exit("Please provide a file, not a directory")

#makes the CV lowercase to make sure the skills arent case sensitive , this is the entire CV for use in "get_mentioned_skills" 
    contents = contents.lower()
    
    print(get_known_skills(contents))
    print(get_mentioned_skills(contents))

#function for splitting the contents of the cv by line and then returning any line that starts with a specified word.
def skills_search(contents, word):
    lines = contents.splitlines()
    for line in lines:
        if line.startswith(word):
            return (line)
          
#function for obtaining the skills from the cv from the specified line and returning them into a new list in a cleaner format            
def get_known_skills(contents):
    result=skills_search(contents, "skills:") 
    result_removed = result.removeprefix("skills:")
    result_split = result_removed.split(",")
    cleaned =[]
    

    for skill in result_split:
        clean_skill = skill.strip().lower()
        if clean_skill not in cleaned:
            cleaned.append(clean_skill)
    return cleaned

#function for checking skills found in the cv against a list of predefined "known skills" and retrunig a list of matched skills/
def get_mentioned_skills(contents):
    found = []
    for skill in known_skills:
        if re.search(r"(?<!\w)" + re.escape(skill) + r"(?!\w)", contents):
            found.append(skill)

    return found

if __name__ == "__main__":
    main()
   




