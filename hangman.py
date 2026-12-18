from pathlib import Path
import random

WORDS_FILE = Path(__file__).with_name("words.txt")

STAGES = [
    """
       ------
       |    |
       |    O
       |   /|\\
       |   / \\
       |
    --------
    """,
    """
       ------
       |    |
       |    O
       |   /|\\
       |   /
       |
    --------
    """,
    """
       ------
       |    |
       |    O
       |   /|\\
       |
       |
    --------
    """,
    """
       ------
       |    |
       |    O
       |   /|
       |
       |
    --------
    """,
    """
       ------
       |    |
       |    O
       |    |
       |
       |
    --------
    """,
    """
       ------
       |    |
       |    O
       |
       |
       |
    --------
    """,
    """
       ------
       |    |
       |
       |
       |
       |
    --------
    """,
]


def load_words(file_path=WORDS_FILE):
    if not file_path.exists():
        raise FileNotFoundError(f"So'zlar fayli topilmadi: {file_path}")

    words = [
        line.strip().lower()
        for line in file_path.read_text(encoding="utf-8").splitlines()
        if line.strip()
    ]

    if not words:
        raise ValueError(f"'{file_path}' fayli bo'sh.")

    return words


def play_hangman():
    words = load_words()
    secret_word = random.choice(words)
    guessed_letters = set()
    lives = len(STAGES) - 1
    attempts = 0
    wrong_attempts = 0

    print("=== HANGMAN O'YINIGA XUSH KELIBSIZ ===")
    print("So'zni harfma-harf toping.")

    while lives > 0:
        print(STAGES[lives])
        display_word = " ".join(
            letter if letter in guessed_letters else "_" for letter in secret_word
        )
        print(f"So'z: {display_word}")
        print(f"Qolgan jonlar: {lives}")
        print(f"Jami urinishlar: {attempts} (Xato urinishlar: {wrong_attempts})")

        if guessed_letters:
            print("Kiritilgan harflar:", ", ".join(sorted(guessed_letters)))

        if "_" not in display_word:
            print(
                f"\nTabriklaymiz! Siz '{secret_word}' so'zini {attempts} ta urinishda topdingiz!"
            )
            return

        guess = input("Bitta harf kiriting: ").strip().lower()

        if len(guess) != 1 or not guess.isalpha():
            print("Iltimos, faqat bitta harf kiriting.")
            continue

        if guess in guessed_letters:
            print(f"Siz '{guess}' harfini allaqachon kiritgansiz.")
            continue

        attempts += 1
        guessed_letters.add(guess)

        if guess in secret_word:
            print(f"To'g'ri! '{guess}' harfi so'zda bor.")
        else:
            lives -= 1
            wrong_attempts += 1
            print(f"Xato! '{guess}' harfi so'zda yo'q.")

    print(STAGES[0])
    print(
        f"\nO'yin tugadi! Yutqazdingiz. Jami {attempts} ta urinish qildingiz. Yashirin so'z: '{secret_word}'"
    )


if __name__ == "__main__":
    play_hangman()
