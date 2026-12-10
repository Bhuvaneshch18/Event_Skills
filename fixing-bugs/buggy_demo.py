# Demo file for the "fixing-bugs" skill.
# Ask your AI assistant: "My code has an error, can you help fix it?"

def add_bonus_points(score_text, bonus):
    # Bug: score_text is a string ("85"), so adding a number (10) causes a TypeError!
    total = score_text + bonus
    return total


print("Final score:", add_bonus_points("85", 10))
