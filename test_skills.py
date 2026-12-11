from skills import get_known_skills, get_mentioned_skills

def test_known_skills():
    text = "name: sam\nskills: python, sql , python\n"
    assert get_known_skills(text) == ["python", "sql"]
    
def test_get_mentioned_skills():
    text = "i know javascript and c++, and i enjoy reading."
    assert get_mentioned_skills(text) == ["javascript", "c++"]