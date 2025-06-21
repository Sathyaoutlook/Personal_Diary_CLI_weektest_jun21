import os
from datetime import datetime

DIARY_PATH = "diary.txt"

def write_new_entry():
    current_timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    print("\nWrite your entry below. Press Enter twice to save.\n")
    entry_lines = []
    while True:
        user_input = input()
        if user_input == "":
            break
        entry_lines.append(user_input)

    formatted_entry = f"\n--- {current_timestamp} ---\n" + "\n".join(entry_lines) + "\n"
    with open(DIARY_PATH, "a") as diary_file:
        diary_file.write(formatted_entry)
    print("Entry saved.")

def display_all_entries():
    if not os.path.exists(DIARY_PATH):
        print("No entries found.")
        return
    with open(DIARY_PATH, "r") as diary_file:
        print("\nAll Entries:\n")
        print(diary_file.read())

def launch_diary_app():
    while True:
        print("1. Write Entry")
        print("2. View Entries")
        print("3. Exit")
        user_choice = input("Choose option: ").strip()

        if user_choice == "1":
            write_new_entry()
        elif user_choice == "2":
            display_all_entries()
        elif user_choice == "3":
            print("Goodbye.")
            break
        else:
            print("Invalid option.")

launch_diary_app()