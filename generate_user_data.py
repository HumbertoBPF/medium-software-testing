# generate_user_data.py file
import json

from faker import Faker

# Generate random user data using Faker
first_name = Faker().first_name()
last_name = Faker().last_name()
email = Faker().email()

user_data = {
    "first_name": first_name,
    "last_name": last_name,
    "email": email,
}
filename = 'medium_user/user_data.json'

# Save the generated user data into a JSON file
with open(filename, 'w') as json_file:
    json.dump(user_data, json_file, indent=4)
