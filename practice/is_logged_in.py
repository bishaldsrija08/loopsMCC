real_password = "python123"
password = input("Enter your password to login: ")

while real_password!=password:
    password = input("Enter your password to login: ")
else:
    print("You're logged in")