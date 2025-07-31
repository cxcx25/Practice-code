import csv
import os

contacts_list = []

def load_contacts_from_csv(filename):
    """Loads contacts from a CSV file into the contacts_list."""
    if os.path.exists(filename):
        print(f"Loading contacts from {filename}...")
        with open(filename, mode='r', encoding='utf-8') as file:
            reader = csv.DictReader(file)
            for row in reader:
                contacts_list.append(row)
        print("Contacts loaded successfully!")
    else:
        print("No contacts file found. Starting with an empty list.")

def display_contacts():
    """Print all contacts currently in the contacts_list"""
    print("--- Current Contacts ---")
    if not contacts_list:
        print("No contacts to display.")
    else:
        for i, contact in enumerate(contacts_list):
            print(f"{i + 1}. Name: {contact['name']}, Phone: {contact['phone']}, Email: {contact['email']}")
    print("-" * 25)

def add_new_contacts():
    """Collects user input for a new contact and returns a dictionary."""
    print("--- Add New Contacts ---")
    name = input("Enter contact's name: ")
    phone = input("Enter phone number: ")
    email = input("Enter email addess: ")

    new_contact = {
        'name': name,
        'phone': phone,
        'email': email
    }

    contacts_list.append(new_contact)
    print("Contact added successfully!")
    print("-" * 25)

def save_contacts_to_csv(filename):
    """Save the list of contacts to s CSV file."""
    fieldnames = ['name', 'phone', 'email']

    try:
        with open(filename, mode='w', newline='', encoding='utf-8') as file:
            writer = csv.DictWriter(file, fieldnames=fieldnames)
            writer.writeheader()
            for contact in contacts_list:
                writer.writerow(contact)
        print(f"All contacts saved to {filename}!")
    except IOError as e:
        print(f"Error: could not save file. {e}")


if __name__ == "__main__":
    filename = "my_contacts.csv"
    load_contacts_from_csv(filename)
    
    
    while True:
        print("\nContact Manager Menu:")
        print("1. View all contacts")
        print("2. Add a new contact")
        print("3. Exit")
        
        
        choice = input("Enter your choice (1, 2, or 3): ")

        if choice == '1':
            display_contacts()
        elif choice == '2':
            add_new_contacts()            
            save_contacts_to_csv(filename)
        elif choice == '3':            
            print("Exiting application. Goodbye!")
            break
        else:
            print("Invalid choice. Please try again.")