from contribution_book.operations import (
    add_member,
    record_payment,
    show_paid_and_owing,
    view_member_history,
    make_backup,
    import_new_members
)

def show_menu():
    print("\nOga Ade's NEPA Bill Conribution Book")
    print("1. Add new member")
    print("2. Record a payment")
    print("3. Show who has paid / who is owing?")
    print("4. View one member's full history")
    print("5. Make a backup")
    print("6. Import members from new_members.txt)")
    print("7. Exit")
    print("=====================================")

def main():
    while True:
        show_menu()
        choice = input("Enter your choice (from 1-7): ").strip()

        if choice == "1":
            name = input("Enter member name: ")
            add_member(name)

        elif choice == "2":
            name = input("Who paid? ")
            amount = input("How much? ")
            month = input("For which month? (e.g. January 2026): ")
            record_payment(name, amount, month)

        elif choice == "3":
            month = input("Which month do you want to check? ")
            show_paid_and_owing(month)

        elif choice == "4":
            name = input("Enter member name: ")
            view_member_history(name)

        elif choice == "5":
            make_backup()

        elif choice == "6":
            import_new_members()

        elif choice == "7":
            print("Goodbye, Chairman Ade. All records are safe.")
            break

        else:
            print("Please choose a number from 1 to 7.")

if __name__ == "__main__":
    main()