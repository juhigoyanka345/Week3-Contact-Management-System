# Simple test file for Contact Manager

import contacts_manager

print("Testing phone validation:")

print(
    contacts_manager.validate_phone("+1 (234) 567-8900")
)

print("Testing email validation:")

print(
    contacts_manager.validate_email("john@example.com")
)