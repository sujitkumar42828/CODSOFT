contacts = []

def add_contact():
    print("\nAdd New Contact")
    name = input("Enter Name: ")
    phone = input("Enter Phone Number: ")
    email = input("Enter Email Id: ")
    address = input("Enter Address: ")

    contact = {
        "name": name,
        "phone": phone,
        "email": email,
        "address": address
    }
    contacts.append(contact)
    print("Contact Added Successfully.")

def view_contacts():

    if len(contacts) == 0:
        print("\nNo Contacts Found.")
        return

    print("\nContact List")

    for i in range(len(contacts)):
        print("\nContact", i + 1)
        print("Name :", contacts[i]["name"])
        print("Phone:", contacts[i]["phone"])
        print("Email:", contacts[i]["email"])
        print("Address:", contacts[i]["address"])

def search_contact():
    name = input("\nEnter Name to Search: ")
    found = False
    for contact in contacts:
        if contact["name"].lower() == name.lower():

            print("\nContact Found")
            print("Name :", contact["name"])
            print("Phone:", contact["phone"])
            print("Email:", contact["email"])
            print("Address:", contact["address"])

            found = True
            break
    if not found:
        print("Contact Not Found.")

def update_contact():

    name = input("\nEnter Name to Update: ")
    found = False
    for contact in contacts:

        if contact["name"].lower() == name.lower():

            contact["phone"] = input("New Phone: ")
            contact["email"] = input("New Email: ")
            contact["address"] = input("New Address: ")

            print("Contact Updated Successfully.")
            found = True
            break

    if not found:
        print("Contact Not Found.")

def delete_contact():
    name = input("\nEnter Name to Delete: ")
    found = False
    for contact in contacts:

        if contact["name"].lower() == name.lower():
            contacts.remove(contact)
            print("Contact Deleted Successfully.")
            found = True
            break

    if not found:
        print("Contact Not Found.")


while True:

    print("\n=== CONTACT BOOK ====")
    print("1. Add Contact")
    print("2. View Contacts")
    print("3. Search Contact")
    print("4. Update Contact")
    print("5. Delete Contact")
    print("6. Exit")

    choice = input("Enter Your Choice: ")

    if choice == "1":
        add_contact()

    elif choice == "2":
        view_contacts()

    elif choice == "3":
        search_contact()

    elif choice == "4":
        update_contact()

    elif choice == "5":
        delete_contact()

    elif choice == "6":
        print("Thank You!")
        break

    else:
        print("Invalid Choice")