# Contact Management System
# Week 3 Project - Functions & Dictionaries

import json
import re
import csv
from datetime import datetime

FILE_NAME = "contacts_data.json"


# =========================
# VALIDATION FUNCTIONS
# =========================

def validate_phone(phone):
    """Validate phone number"""

    digits = re.sub(r'\D', '', phone)

    if 10 <= len(digits) <= 15:
        return True, digits

    return False, None


def validate_email(email):
    """Validate email format"""

    pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'

    return re.match(pattern, email) is not None


# =========================
# FILE FUNCTIONS
# =========================

def load_contacts():
    """Load contacts from JSON file"""

    try:
        with open(FILE_NAME, "r") as file:
            contacts = json.load(file)

        print("✅ Contacts loaded successfully.")
        return contacts

    except FileNotFoundError:
        print("✅ No existing contacts file found. Starting fresh.")
        return {}

    except json.JSONDecodeError:
        print("❌ Error reading contacts file.")
        return {}


def save_contacts(contacts):
    """Save contacts to JSON"""

    with open(FILE_NAME, "w") as file:
        json.dump(contacts, file, indent=4)

    print("✅ Contacts saved successfully.")


# =========================
# CONTACT FUNCTIONS
# =========================

def add_contact(contacts):
    """Add new contact"""

    print("\n--- ADD NEW CONTACT ---")

    while True:

        name = input("Enter contact name: ").strip().title()

        if name == "":
            print("❌ Name cannot be empty.")
            continue

        if name in contacts:
            print("❌ Contact already exists.")
            return

        break

    while True:

        phone = input("Enter phone number: ").strip()

        valid, cleaned_phone = validate_phone(phone)

        if valid:
            break

        print("❌ Invalid phone number.")

    while True:

        email = input("Enter email (optional): ").strip()

        if email == "" or validate_email(email):
            break

        print("❌ Invalid email format.")

    address = input("Enter address (optional): ").strip()

    group = input(
        "Enter group (Friends/Family/Work/Other): "
    ).strip().title()

    if group == "":
        group = "Other"

    contacts[name] = {
        "phone": cleaned_phone,
        "email": email if email else "N/A",
        "address": address if address else "N/A",
        "group": group,
        "created_at": datetime.now().isoformat(),
        "updated_at": datetime.now().isoformat()
    }

    print(f"✅ Contact '{name}' added successfully.")


def search_contact(contacts):
    """Search contact by name"""

    print("\n--- SEARCH CONTACT ---")

    search = input("Enter name to search: ").strip().lower()

    found = False

    for name, info in contacts.items():

        if search in name.lower():

            found = True

            print("\n" + "=" * 50)
            print(f"👤 Name    : {name}")
            print(f"📞 Phone   : {info['phone']}")
            print(f"📧 Email   : {info['email']}")
            print(f"📍 Address : {info['address']}")
            print(f"👥 Group   : {info['group']}")
            print("=" * 50)

    if not found:
        print("❌ No contact found.")


def update_contact(contacts):
    """Update existing contact"""

    print("\n--- UPDATE CONTACT ---")

    name = input("Enter contact name to update: ").strip().title()

    if name not in contacts:
        print("❌ Contact not found.")
        return

    print("Leave field empty to keep old value.")

    new_phone = input("New phone: ").strip()

    if new_phone:

        valid, cleaned_phone = validate_phone(new_phone)

        if valid:
            contacts[name]["phone"] = cleaned_phone
        else:
            print("❌ Invalid phone. Old phone kept.")

    new_email = input("New email: ").strip()

    if new_email:

        if validate_email(new_email):
            contacts[name]["email"] = new_email
        else:
            print("❌ Invalid email. Old email kept.")

    new_address = input("New address: ").strip()

    if new_address:
        contacts[name]["address"] = new_address

    new_group = input("New group: ").strip().title()

    if new_group:
        contacts[name]["group"] = new_group

    contacts[name]["updated_at"] = datetime.now().isoformat()

    print("✅ Contact updated successfully.")


def delete_contact(contacts):
    """Delete contact"""

    print("\n--- DELETE CONTACT ---")

    name = input("Enter contact name to delete: ").strip().title()

    if name not in contacts:
        print("❌ Contact not found.")
        return

    confirm = input(
        f"Are you sure you want to delete '{name}'? (y/n): "
    ).lower()

    if confirm == "y":

        del contacts[name]

        print("✅ Contact deleted successfully.")

    else:
        print("Deletion cancelled.")


def display_all_contacts(contacts):
    """Display all contacts"""

    print("\n--- ALL CONTACTS ---")

    if not contacts:
        print("No contacts available.")
        return

    print("=" * 60)

    for name, info in contacts.items():

        print(f"👤 {name}")
        print(f"📞 Phone   : {info['phone']}")
        print(f"📧 Email   : {info['email']}")
        print(f"📍 Address : {info['address']}")
        print(f"👥 Group   : {info['group']}")
        print("-" * 60)


def export_to_csv(contacts):
    """Export contacts to CSV"""

    with open("contacts_export.csv", "w", newline="") as file:

        writer = csv.writer(file)

        writer.writerow([
            "Name",
            "Phone",
            "Email",
            "Address",
            "Group"
        ])

        for name, info in contacts.items():

            writer.writerow([
                name,
                info["phone"],
                info["email"],
                info["address"],
                info["group"]
            ])

    print("✅ Contacts exported to contacts_export.csv")


def statistics(contacts):
    """Display statistics"""

    print("\n--- CONTACT STATISTICS ---")

    total = len(contacts)

    print(f"Total Contacts: {total}")

    groups = {}

    for info in contacts.values():

        group = info["group"]

        groups[group] = groups.get(group, 0) + 1

    print("\nContacts by Group:")

    for group, count in groups.items():
        print(f"{group}: {count}")


# =========================
# MENU SYSTEM
# =========================

def menu():

    contacts = load_contacts()

    while True:

        print("\n" + "=" * 50)
        print("      CONTACT MANAGEMENT SYSTEM")
        print("=" * 50)

        print("1. Add New Contact")
        print("2. Search Contact")
        print("3. Update Contact")
        print("4. Delete Contact")
        print("5. View All Contacts")
        print("6. Export to CSV")
        print("7. View Statistics")
        print("8. Exit")

        print("=" * 50)

        choice = input("Enter your choice (1-8): ")

        if choice == "1":

            add_contact(contacts)
            save_contacts(contacts)

        elif choice == "2":

            search_contact(contacts)

        elif choice == "3":

            update_contact(contacts)
            save_contacts(contacts)

        elif choice == "4":

            delete_contact(contacts)
            save_contacts(contacts)

        elif choice == "5":

            display_all_contacts(contacts)

        elif choice == "6":

            export_to_csv(contacts)

        elif choice == "7":

            statistics(contacts)

        elif choice == "8":

            save_contacts(contacts)

            print("\nThank you for using Contact Management System!")

            break

        else:

            print("❌ Invalid choice. Try again.")


# =========================
# MAIN PROGRAM
# =========================

if __name__ == "__main__":
    menu()