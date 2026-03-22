# logical operators = evaluate multiple conditions (or,and,not)
#                     or = at least one condition must be true
#                     and = both conditions must be true
#                     not = inverts the condition (not false, not true)


# conditional expression = A one line shortcut for the if else statement
#                          X if condition else Y

# user_role = "user"
# access_level = "Full Access" if user_role == "guest" else "Limited Access"


# IMPORTANT STRING FUNCTIONS

# result = len(name)
# result = name.find("O")
# result = name.rfind()
# name = name.upper()
# name = name.lower()
# result = name.isaplha()
# result = name.isdigit()4
#phone_number.count()
# phone_number.replace("_", "")



username = input("Enter your username: ")

if len(username) > 12:
    print("Your username can't be more than 12 characters.")
elif not username.find(" ") == -1:
    print("Your username cannot contain spaces.")
else:
    print(f"Welcome {username}.")





















