import random

HIGHSCORE_FILE = "highscore.txt"

def shuffle_questions(questions):
    shuffled = questions.copy()
    random.shuffle(shuffled)
    return shuffled

def check_answer(question, selected):
    return selected == question["answer"]

def get_performance_message(score, total):
    percentage = (score / total) * 100
    if percentage == 100:
        return "🏆 Perfect score! You're a Python master!"
    elif percentage >= 80:
        return "🔥 Excellent! You really know your Python!"
    elif percentage >= 60:
        return "👍 Good job! A little more practice and you'll ace it!"
    elif percentage >= 40:
        return "📚 Not bad, but keep studying Python basics."
    else:
        return "💡 Keep practicing! Python gets easier with time."

def load_highscore():
    try:
        with open(HIGHSCORE_FILE, "r") as f:
            return int(f.read().strip())
    except (FileNotFoundError, ValueError):
        return 0

def save_highscore(score):
    current = load_highscore()
    if score > current:
        with open(HIGHSCORE_FILE, "w") as f:
            f.write(str(score))
        return True   # new high score achieved
    return False