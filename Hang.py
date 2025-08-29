import random, os, sys

HANGMANPICS = [
    """
     +---+
     |   |
         |
         |
         |
         |
   =========""",
    """
     +---+
     |   |
     O   |
         |
         |
         |
   =========""",
    """
     +---+
     |   |
     O   |
     |   |
         |
         |
   =========""",
    """
     +---+
     |   |
     O   |
    /|   |
         |
         |
   =========""",
    """
     +---+
     |   |
     O   |
    /|\  |
         |
         |
   =========""",
    """
     +---+
     |   |
     O   |
    /|\  |
    /    |
         |
   =========""",
    """
     +---+
     |   |
     O   |
    /|\  |
    / \  |
         |
   ========="""
]

WORDS = ["python","hangman","linux","docker","spark","pandas","yemen"]

def clear(): os.system("cls" if os.name=="nt" else "clear")

def play():
    word = random.choice(WORDS)
    correct, wrong = set(), set()
    tries = len(HANGMANPICS)-1

    while tries >= 0:
        clear()
        print(HANGMANPICS[len(HANGMANPICS)-1-tries])
        print("الكلمة:", " ".join(ch if ch in correct else "_" for ch in word))
        print("أخطاء:", " ".join(wrong) if wrong else "لا يوجد", "| المحاولات:", tries)

        if all(ch in correct for ch in word): 
            print("🎉 فزت! الكلمة:", word); return
        if tries == 0: 
            print("❌ خسرت! الكلمة:", word); return

        g = input("أدخل حرفًا: ").lower()
        if len(g)!=1 or not g.isalpha() or g in correct|wrong: continue
        (correct if g in word else wrong).add(g)
        if g not in word: tries -= 1

if __name__=="__main__":
    try:
        while True:
            play()
            if input("تلعب مرة أخرى؟ (y/n): ").lower()!="y": break
    except KeyboardInterrupt:
        sys.exit("\nتم الإنهاء.")
