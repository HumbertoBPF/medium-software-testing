import re


class MediumUser:
    def __init__(self, first_name: str, last_name: str, email: str, password: str):
        self.first_name: str = self.__validate_first_name(first_name)
        self.last_name: str = self.__validate_last_name(last_name)
        self.email: str = self.__validate_email(email)
        self.password: str = self.__validate_password(password)

    def __validate_name(self, name: str) -> str:
        stripped_name = name.strip()
        if stripped_name == "":
            raise AttributeError("The name cannot be empty")
        return stripped_name

    def __validate_first_name(self, first_name: str) -> str:
        try:
            validated_first_name = self.__validate_name(first_name)
        except AttributeError:
            raise AttributeError("The first name cannot be empty")

        return validated_first_name

    def __validate_last_name(self, last_name: str) -> str:
        try:
            validated_last_name = self.__validate_name(last_name)
        except AttributeError:
            raise AttributeError("The last name cannot be empty")

        return validated_last_name

    def __validate_email(self, email: str) -> str:
        email_pattern = r"(^[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+$)"
        if not re.fullmatch(email_pattern, email):
            raise AttributeError(f"Invalid email: {email}")
        return email

    def __validate_password(self, password: str) -> str:
        if re.search(r"\s", password):
            raise AttributeError("Password has white spaces")

        if not re.search(r"\d", password):
            raise AttributeError("Password must contain at least one digit")

        if not re.search(r"[a-z]", password):
            raise AttributeError("Password must contain at least one lowercase letter")

        if not re.search(r"[A-Z]", password):
            raise AttributeError("Password must contain at least one uppercase letter")

        special_character_pattern = r"[@_!#$%^&*()<>?\/\|}{~:]"

        if not re.search(special_character_pattern, password):
            raise AttributeError("Password must contain at least one special character")

        if len(password) < 8 or len(password) > 128:
            raise AttributeError("The password must be between 8 and 128 characters long")

        return password
