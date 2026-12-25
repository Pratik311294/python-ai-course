# def divide(a, b):
#     try:
#         result = a / b
#     except ZeroDivisionError:
#         print("Cannot divide by zero.")
#         return None
#     else:
#         print("Division worked.")
#         return result
#     finally:
#         print("Done with divide().")


# print(divide(10, 2))
# print(divide(5, 0))

for text in ["42", "abc", "3.5"]:
    try:
        number = int(text)
        print(number)
    except ValueError:
        # raise ValueError(f"{text!r} is not a whole number")
        print(f"{text!r} is not a whole number")