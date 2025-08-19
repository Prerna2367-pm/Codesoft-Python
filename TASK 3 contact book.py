contacts = []  # Global list to store contacts

def add_contact():
    name = input("Enter name: ").strip()
    phone = input("Enter phone number: ").strip()
    email = input("Enter email: ").strip()
    
    contact = {"name": name, "phone": phone, "email": email}
    contacts.append(contact)
    print(f"✅ Contact {name} added successfully!")

def view_contacts():
    if not contacts:
        print("No contacts found.")
        return
    
    print("\n--- Contact List ---")
    for i, contact in enumerate(contacts, start=1):
        print(f"{i}. {contact['name']} - {contact['phone']} - {contact['email']}")

def search_contact():
    name = input("Enter the name to search: ").strip().lower()
    found = False
    for contact in contacts:
        if contact["name"].lower() == name:
            print(f"✅ Found: {contact['name']} - {contact['phone']} - {contact['email']}")
            found = True
            break
    if not found:
        print("❌ Contact not found.")

def delete_contact():
    name = input("Enter the name to delete: ").strip().lower()
    for contact in contacts:
        if contact["name"].lower() == name:
            contacts.remove(contact)
            print(f"✅ Contact {contact['name']} deleted successfully.")
            return
    print("❌ Contact not found.")

def update_contact():
    name = input("Enter the name to update: ").strip().lower()
    for contact in contacts:
        if contact["name"].lower() == name:
            print(f"Editing contact: {contact['name']}")
            contact["phone"] = input("Enter new phone number: ").strip()
            contact["email"] = input("Enter new email: ").strip()
            print(f"✅ Contact {contact['name']} updated successfully.")
            return
    print("❌ Contact not found.")

def main():
    while True:
        print("\n--- Contact Management System ---")
        print("1. Add new contact")
        print("2. View all contacts")
        print("3. Search for a contact")
        print("4. Delete a contact")
        print("5. Update a contact")
        print("6. Exit")

        try:
            choice = int(input("Enter your choice (1-6): "))
        except ValueError:
            print("Invalid input. Please enter a number from 1 to 6.")
            continue

        if choice == 1:
            add_contact()
        elif choice == 2:
            view_contacts()
        elif choice == 3:
            search_contact()
        elif choice == 4:
            delete_contact()
        elif choice == 5:
            update_contact()
        elif choice == 6:
            print("👋 Exiting program. Goodbye!")
            break
        else:
            print("Invalid choice, please enter a number from 1 to 6.")

if __name__ == "__main__":
    main()
