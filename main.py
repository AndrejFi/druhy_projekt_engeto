"""
projekt_2.py: druhý projekt do Engeto Online Python Akademie

author: Andrej Šlechtický
email: andrej42@email.cz
"""
import random
import time


DIGITS = 4


def generate_secret() -> str:
    """
    Vygeneruje náhodné čtyřmístné číslo s unikátními číslicemi,
    které nezačíná nulou.
    """
    digits = list("0123456789")
    first_digit = random.choice(digits[1:])  # nesmí začínat nulou
    digits.remove(first_digit)
    rest = random.sample(digits, DIGITS - 1)
    return first_digit + "".join(rest)


def valid_guess(guess: str) -> tuple[bool, str]:
    """
    Ověří, zda je vstup uživatele platný tip.
    Vrací dvojici (validní/nevalidní, chybová zpráva).
    """
    if not guess.isdigit():
        return False, "Zadej pouze číslice!"
    if len(guess) != DIGITS:
        return False, f"Číslo musí mít {DIGITS} číslice!"
    if guess[0] == "0":
        return False, "Číslo nesmí začínat nulou!"
    if len(set(guess)) != DIGITS:
        return False, "Číslo nesmí obsahovat duplicitní číslice!"
    return True, ""


def count_bulls_and_cows(secret: str, guess: str) -> tuple[int, int]:
    """
    Spočítá počet bulls a cows pro daný tip.
    Bulls = správná číslice na správném místě.
    Cows = správná číslice na špatném místě.
    """
    bulls = sum(s == g for s, g in zip(secret, guess))
    cows = sum(min(secret.count(d), guess.count(d)) for d in set(guess)) - bulls
    return bulls, cows


def format_result(bulls: int, cows: int) -> str:
    """Vrátí správně zformátovaný text výsledku (singulár/plurál)."""
    bull_word = "bull" if bulls == 1 else "bulls"
    cow_word = "cow" if cows == 1 else "cows"
    return f"{bulls} {bull_word}, {cows} {cow_word}"


def play_game() -> None:
    """Spustí jednu hru Bulls & Cows."""
    print("Hi there!")
    print("-----------------------------------------------")
    print("I've generated a random 4 digit number for you.")
    print("Let's play a bulls and cows game.")
    print("-----------------------------------------------")

    secret = generate_secret()
    attempts = 0
    start_time = time.time()

    while True:
        print("-----------------------------------------------")
        guess = input("Enter a number:\n>>> ").strip()
        valid, error = valid_guess(guess)
        if not valid:
            print(error)
            continue

        attempts += 1
        if guess == secret:
            duration = round(time.time() - start_time, 1)
            print(f"Correct, you've guessed the right number")
            print(f"in {attempts} guesses!")
            print("-----------------------------------------------")
            print("That's amazing!")
            print(f"Time taken: {duration} seconds")
            break

        bulls, cows = count_bulls_and_cows(secret, guess)
        print(format_result(bulls, cows))


def main() -> None:
    """Hlavní funkce – umožňuje opakované hraní."""
    while True:
        play_game()
        again = input("Do you want to play again? (y/n): ").strip().lower()
        if again != "y":
            print("Thanks for playing. Goodbye!")
            break


if __name__ == "__main__":
    main()
