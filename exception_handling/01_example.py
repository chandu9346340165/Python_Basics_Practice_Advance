try:
    num = int(input("enter number : "))
    if num % 2 == 0:
        print("even")
    else:
        print("odd")

except ValueError as e:
    print("Invalid vales")