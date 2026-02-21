from core.exceptions.exceptions import InvalidEmailException


class Customer:
    def __init__(self, id, name, email):
        self.id = id
        self.name = name
        self.email = email

        if not self.validate_email():
            raise InvalidEmailException(f"Invalid email: {self.email}")

    def validate_email(self):
        if "@" not in self.email or self.email.count("@") != 1:
            return False

        local, domain = self.email.split("@")

        if len(local) == 0 or len(domain) == 0:
            return False

        if "." not in domain:
            return False

        return True