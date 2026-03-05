'''
Requirements:
- Add guest
- Modify guest
- Remove guest
- Sort guests
- Show number of guests
- Show invitations

Validations:
- No empty strings
- Format strings nicely
- No duplicate names

checklist -
1)I can write complex and nested data structures wherever needed to organize, sort, and manipulate data efficiently in my code.
2)I can write complex functions with varying parameters and call them where needed in different situations.
3)I can write complex and nested loops wherever possible to make my code more efficient.
4)I clearly and thoroughly use comments in my code to 
explain what each part does and why it’s there, and my pseudocode is detailed, well-organized, and effectively outlines the steps needed to solve the 
problem.

'''
# Guest list
guests = []


def add_guest(name):
    '''Add a guest to the list.'''
    if not name:
        print("Invalid name.")
        return
    if name in guests:
        print("Guest already exists.")
        return
    guests.append(name)
    print(f"Added guest: {name}")


def modify_guest(old_name, new_name):
    '''Modify an existing guest's name.'''
    if not new_name:
        print("Invalid new name.")
        return
    if new_name in guests:
        print("Guest with that name already exists.")
        return
    try:
        index = guests.index(old_name)
        guests[index] = new_name
        print(f"Modified guest: {old_name} is changed to {new_name}")
    except ValueError:
        print("Guest not found.")


def remove_guest(name):
    '''Remove a guest from the list.'''
    if name in guests:
        guests.remove(name)
        print(f"Removed guest: {name}")
    else:
        print("Guest not found.")


def sort_guests():
    '''Sort the guest list alphabetically.'''
    guests.sort()
    print("Guests sorted.")


def show_number_of_guests():
    '''Show the number of guests.'''
    print(f"Number of guests: {len(guests)}")


def show_invitations():
    '''Show invitations for all guests.'''
    print("Invitations:")
    for guest in guests:
        print(f"  Hi {guest}, you are invited to dinner!")


def main():
    '''Main function to run the guest list manager.'''
    print("Welcome to the Guest List Manager!")
    while True:
        print("\nOptions:")
        print("1. Add Guest")
        print("2. Modify Guest")
        print("3. Remove Guest")
        print("4. Sort Guests")
        print("5. Show Number of Guests")
        print("6. Show Invitations")
        print("7. Exit")

        choice = input("Enter your choice: ")
        if choice == '1':
            name = input("Enter guest name to add: ")
            add_guest(name)
        elif choice == '2':
            old_name = input("Enter the name of the guest to modify: ")
            new_name = input("Enter the new name for the guest: ")
            modify_guest(old_name, new_name)
        elif choice == '3':
            name = input("Enter guest name to remove: ")
            remove_guest(name)
        elif choice == '4':
            sort_guests()
        elif choice == '5':
            show_number_of_guests()
        elif choice == '6':
            show_invitations()
        elif choice == '7':
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()
