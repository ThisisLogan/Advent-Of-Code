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
                    midpoint = len(i) // 2
                    if str(i[:midpoint]) == str(i[midpoint:]):
                        password = password + int(i)

except FileNotFoundError:
    print(f"Error: The file '{file_path}' was not found.")
except Exception as e:
    print(f"An error occurred: {e}")
print("Password =", int(password))
