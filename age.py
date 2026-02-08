age = input("Enter your age: ")

# Check if the input contains only digits
if age.isdigit():
    age = int(age)

    if age > 0:
        print("Age is valid 👍")
    else:
        print("Not valid")
else:
    print("Not valid")
