symbol = input("Enter the symbol (e.g., +, *, #): ")
rows = int(input("Enter the number of rows: "))

print("\n--- Right Half Pyramid ---")
for i in range(1, rows + 1):
    print(symbol * i)

print("\n--- Full Pyramid ---")
for i in range(1, rows + 1):
  
    print(" " * (rows - i), end="")

    print((symbol + " ") * i)