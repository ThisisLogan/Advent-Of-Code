file_path = "../input.txt"

password = 0

try:
    with open(file_path, "r", encoding="utf-8") as file:
        lines = file.readlines()
        for line in lines:
            chars = line.split(",")
            for nums in chars:
                numsarr = []
                (firstnums, lastnums) = nums.split("-")
                for i in range(int(firstnums), int(lastnums) + 1):
                    numsarr.append(str(i))
                for i in numsarr:
                    if len(i) % 2 == 0:
                        midpoint = len(i) // 2
                        if str(i[:midpoint]) == str(i[midpoint:]):
                            password = password + int(i)
                            continue
                    elif i[0] * len(i) == i:
                        if len(i) < 2:
                            continue
                        password = password + int(i)
                        continue
                    if len(i) < 4:
                        continue
                    lencount = 1
                    charcount = 1
                    while lencount <= len(i) and lencount < 4:
                        if i[0:charcount] * (len(i) // lencount) == i:
                            password = password + int(i)
                            charcount = charcount + 1
                            lencount = lencount + 1
                            continue
                        charcount = charcount + 1
                        lencount = lencount + 1

except FileNotFoundError:
    print(f"Error: The file '{file_path}' was not found.")
except Exception as e:
    print(f"An error occurred: {e}")
print("Password =", int(password))
