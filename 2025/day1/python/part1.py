file_path = "../input.txt"

dial = 50
password = 0

try:
    with open(file_path, "r", encoding="utf-8") as file:
        lines = file.readlines()
        for line in lines:
            operator = line[0:1].strip()
            num = line[1:].strip()
            if operator == "L":
                dial = dial - int(num)
            elif operator == "R":
                dial = dial + int(num)
            if dial < 0:
                while dial < 0:
                    dial = dial + 100
            if dial >= 99:
                while dial >= 99:
                    dial = dial - 100
            if dial == 0:
                password = password + 1
except FileNotFoundError:
    print(f"Error: The file '{file_path}' was not found.")
except Exception as e:
    print(f"An error occurred: {e}")
print("Password =", int(password))
