from dataclasses import dataclass


@dataclass
class Contact:
    name: str
    phone: str

    def __str__(self) -> str:
        return f"Name: {self.name} | Number: {self.phone}"
