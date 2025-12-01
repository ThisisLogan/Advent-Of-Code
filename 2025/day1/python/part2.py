file_path = "../input.txt"

dial = 50
prevdial = dial
password = 0

try:
    with open(file_path, "r", encoding="utf-8") as file:
        lines = file.readlines()
        for line in lines:
            operator = line[0:1].strip()
            num = line[1:].strip()
            if operator == "L":
                count = 0
                while count < int(num):
                    dial = dial - 1
                    if dial == 0:
                        if prevdial != 0:
                            password = password + 1
                    if dial == -1:
                        dial = 99
                    prevdial = dial
                    count = count + 1
            elif operator == "R":
                count = 0
                while count < int(num):
                    dial = dial + 1
                    if dial == 100:
                        if prevdial != 0:
                            password = password + 1
                        dial = 0
                    prevdial = dial
                    count = count + 1
            prevdial = dial
except FileNotFoundError:
    print(f"Error: The file '{file_path}' was not found.")
except Exception as e:
    print(f"An error occurred: {e}")
print("Password =", int(password))
