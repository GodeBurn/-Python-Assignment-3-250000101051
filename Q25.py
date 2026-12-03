# Q25: Check whether two strings are equal, ignoring their case.

str1 = input("Enter the first string: ")
str2 = input("Enter the second string: ")

if str1 == "" or str2 == "":
    print("Error: Both strings should be non-empty.")
else:
    if str1.lower() == str2.lower():
        print("The two strings are equal (ignoring case).")
    else:
        print("The two strings are not equal.")

