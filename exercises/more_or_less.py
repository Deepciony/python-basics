import random

ROUNDS = 5


def is_correct(current, upcoming, guess):
    """M = next number is higher, L = lower. A tie counts as correct."""
    return (
        upcoming == current
        or (upcoming > current and guess == "M")
        or (upcoming < current and guess == "L")
    )


def main():
    print("----More or Less Game----")
    current = random.randint(1, 10)
    correct = 0
    while correct < ROUNDS:
        guess = input(
            f"รอบปัจจุบัน: {correct + 1} เลขที่สุ่มได้: {current} "
            "ทายว่าเลขต่อไป มากกว่า (M) หรือ น้อยกว่า (L) :"
        ).strip().upper()
        upcoming = random.randint(1, 10)
        print(f"Random Number:{upcoming}")
        if not is_correct(current, upcoming, guess):
            print("คำตอบของคุณ:ไม่ถูกต้อง")
            print(f"คุณทำได้ {correct} รอบ คุณแพ้!!")
            return
        print("คำตอบของคุณ:ถูกต้อง")
        print("-----------------------")
        current = upcoming
        correct += 1
    print(f"คุณทำได้ {correct} รอบ คุณชนะ!!")


if __name__ == "__main__":
    main()
