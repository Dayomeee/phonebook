from models import Contact
from storage import load_contacts, save_contacts, log


class ContactBook:
    def __init__(self) -> None:
        self.contacts = load_contacts()

    def add(self, name: str, number: str) -> None:
        self.contacts[name] = Contact(name, number)
        save_contacts(self.contacts)
        log("Contact added")

    def find(
        self, name: str
    ) -> (
        dict[str, Contact] | None
    ):  # Не знаю как правильно отметить что может вывеститсь еще, надеюсь отметил правильно
        try:
            contact = self.contacts[name]
            log("Contact was found by name")
            return contact
        except KeyError:
            return None

    def delete(self, name: str) -> bool:
        try:
            del self.contacts[name]
            save_contacts(self.contacts)
            log("Contact was deleted")
            return True
        except KeyError:
            return False

    def all(self) -> None:
        log("All contacts were shown")
        return list(self.contacts.values())


def main():
    contactbook = ContactBook()

    while True:
        print(
            "Choose operation:",
            "1. Add contact",
            "2. Find by name",
            "3. Delete contact",
            "4. Show all",
            "5. Exit",
            sep="\n",
        )

        operation = input()

        if operation == "1":
            print("How you want to call contact:", end=" ")
            name = input().lower()
            print(f"Which number {name} have:", end=" ")
            number = input()

            contactbook.add(name, number)
            print("Contact added!")

        elif operation == "2":
            print("Enter the name of the contact you would like to find:", end=" ")
            name = input().lower()

            contact = contactbook.find(name)

            if contact is not None:
                print(contact)
            else:
                print("Contact not found")

        elif operation == "3":
            print("Choose contact to delete:", end=" ")
            name = input().lower()

            if contactbook.delete(name):
                print("Contact has been deleted")
            else:
                print("Contact not found")

        elif operation == "4":
            contacts = contactbook.all()

            for contact in contacts:
                print(contact)

        elif operation == "5":
            log("The program has been closed")
            break

        else:
            print("Unknown option")
            log(f"An unknown command was entered({operation})")


if __name__ == "__main__":
    main()
