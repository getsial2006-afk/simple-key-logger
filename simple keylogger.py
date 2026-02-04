Ethical Keystroke Logger (With User Consent)

def main():
    print("=== Ethical Keystroke Logger ===")
    print("This program will log what you type INSIDE this application only.")
    consent = input("Do you give permission to log your input? (yes/no): ").lower()

    if consent != "yes":
        print("Permission denied. Program exiting.")
        return

    print("\nStart typing. Type 'exit' to stop.\n")

    with open("keystroke_log.txt", "a") as file:
        while True:
            text = input(">> ")
            if text.lower() == "exit":
                print("Logging stopped.")
                break
            file.write(text + "\n")

    print("Your input has been saved to keystroke_log.txt")

if _name_ == "_main_":
    main()