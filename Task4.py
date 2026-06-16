# try:
#     age = int(input("Enter your age"))

#     if age < 18:
#         print("Not Eligible")
#     else:
#         print("Eligible for vote")

# finally:
#     print("Thank you!")

# ---------------------------------------------------------

# try:
#     num = int(input("Enter a number"))
    
#     result = 100 / num
#     print(result)

# except ZeroDivisionError:
#     print("Zero se divide nahi kar sakte")

# except ValueError:
#     print("Sirf number enter karo")

# -------------------------------------------------

try:
    number = int(input("Enter a number"))
    result = 100 / number
    print(f"Result: {result}")

except ZeroDivisionError:
    print("Zero se divide nahi kar sakte")

except ValueError:
    print("Sirf number enter karo")