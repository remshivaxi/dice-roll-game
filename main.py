from game_logic import play_round
from utils import display_result

def main():
    while True:
        print("\n--- Dice Roll Game ---")
        print("1. Play Round")
        print("2. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            p1, p2, result = play_round()
            display_result(p1, p2, result)

        elif choice == "2":
            print("Exiting game...")
            break

        else:
            print("Invalid choice")

if __name__ == "__main__":
    main()