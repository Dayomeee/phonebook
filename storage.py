import json
from models import Contact
from dataclasses import asdict


def load_contacts():
    try:
        with open("contacts.json", "r", encoding="utf-8") as f:
            dict1 = json.load(f)
            contacts = {}
            for k, v in dict1.items():
                contacts[k] = Contact(v["name"], v["phone"])
            return contacts

    except FileNotFoundError:
        return {}


def save_contacts(contacts):
    dict_contacts = {}
    for key, value in contacts.items():
        dict_contacts[key] = asdict(value)

    with open("contacts.json", "w", encoding="utf-8") as f:
        json.dump(dict_contacts, f, ensure_ascii=False, indent=2)


def log(message):
    with open("operations.txt", "a", encoding="utf-8") as f:
        f.write(message + "\n")
