import json

import pytest

from medium_user.model import MediumUser


def load_user_data():
    with open('user_data.json', 'r', encoding='utf-8') as file:
        return json.load(file)


def get_first_name():
    return load_user_data()["first_name"]


def get_last_name():
    return load_user_data()["last_name"]


def get_email():
    return load_user_data()["email"]


def generate_too_long_password():
    too_long_password = ""
    for _ in range(17):
        too_long_password += "P@ssw0rd"
    return too_long_password


@pytest.mark.parametrize("first_name, last_name, email, password, error_msg", [
    (get_first_name(), get_last_name(), get_email(), "P@ssw0rd", ""),
    ("", get_last_name(), get_email(), "P@ssw0rd", "The first name cannot be empty"),
    (get_first_name(), "", get_email(), "P@ssw0rd", "The last name cannot be empty"),
    (get_first_name(), get_last_name(), "john.doe", "P@ssw0rd", "Invalid email: john.doe"),
    (get_first_name(), get_last_name(), "john.doe @test.com", "P@ssw0rd", "Invalid email: john.doe @test.com"),
    (get_first_name(), get_last_name(), get_email(), "P@ss w0rd", "Password has white spaces"),
    (get_first_name(), get_last_name(), get_email(), "P@ssword", "Password must contain at least one digit"),
    (get_first_name(), get_last_name(), get_email(), "p@ssw0rd", "Password must contain at least one lowercase letter"),
    (get_first_name(), get_last_name(), get_email(), "P@SSW0RD", "Password must contain at least one uppercase letter"),
    (get_first_name(), get_last_name(), get_email(), "Passw0rd", "Password must contain at least one special character"),
    (get_first_name(), get_last_name(), get_email(), "P@sw0rd", "The password must be between 8 and 128 characters long"),
    (get_first_name(), get_last_name(), get_email(), generate_too_long_password(), "The password must be between 8 and 128 characters long"),
])
def test_model_user(first_name, last_name, email, password, error_msg):
    # Happy flow
    if error_msg == "":
        user = MediumUser(first_name=first_name, last_name=last_name, email=email, password=password)
        assert user.first_name == first_name
        assert user.last_name == last_name
        assert user.email == email
        assert user.password == password
    # Unhappy flow
    else:
        with pytest.raises(AttributeError) as e:
            user = MediumUser(first_name=first_name, last_name=last_name, email=email, password=password)
            # Assert the output user is None
            assert user is None
            # Assert the AttributeError has the expected message
            assert error_msg in str(e)
