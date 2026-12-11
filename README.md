# CV Skills Extractor

A simple Python script that reads a CV, pulls out the skills from its Skills section, and searches the whole CV for a list of known skills.

## How to run

```
python skills.py cv.txt
```

## What it does

- Finds the Skills section of the CV and turns it into a clean list (no extra spaces, no duplicates)
- Searches the whole CV for a list of known skills, matching whole words only (so "java" doesn't match "javascript")

## Running the tests

```
pytest test_skills.py
```

## What I learned

- Used re.escape so skills with special characters like C++ are matched correctly
- Handled bad input: missing arguments, missing files and directories
- Split my code into functions with parameters and a main(), so each part can be tested on its own
