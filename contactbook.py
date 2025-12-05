contact_book = {}

def add_contact():
    name = input("Enter contact name ")
    if name in contact_book:
        print("Contact already exists")
    else:
        phone = input("Enter phone number")
        contact_book[name] = phone
        print("Contact added successfully")

def view_contacts():
    if not contact_book:
        print("No contacts available")
    else:
        for name, phone in contact_book.items():
            print(f"Name: {name}, Phone: {phone}")

def search_contact():
    name = input("Enter contact name to search: ")
    if name in contact_book:
        print(f"Name: {name}, Phone: {contact_book[name]}")
    else:
        print("Contact not found")

def update_contact():
    name = input("Enter contact name to update")
    if name in contact_book:
        phone = input("Enter new phone number ")
        contact_book[name] = phone
        print("Contact updated successfully")
    else:
        print("Contact not found")

def delete_contact():
    name = input("Enter contact name to delete")
    if name in contact_book:
        del contact_book[name]
        print("Contact deleted successfully")
    else:
        print("Contact not found")

while True:

    print("1. Add Contact")
    print("2. View Contacts")
    print("3. Search Contact")
    print("4. Update Contact")
    print("5. Delete Contact")
    print("6. Exit")
    
    choice = input("choose an option ")
    
    if choice == '1':
        add_contact()
    elif choice == '2':
        view_contacts()
    elif choice == '3':
        search_contact()
    elif choice == '4':
        update_contact()
    elif choice == '5':
        delete_contact()
    elif choice == '6':
        print("Exiting contact book")
        break
    else:
        print("Invalid choice please try again")
