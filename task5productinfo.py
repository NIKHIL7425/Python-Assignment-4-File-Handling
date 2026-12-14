# Task 5: Create Product Info File
with open("products.txt", "w") as file:

    for i in range(3):
        print("\nEnter Product", i + 1)

        name = input("Enter product name: ")
        price = input("Enter product price: ")

        file.write(name + " | " + price + "\n")

print("\nProduct details saved successfully!")

with open("products.txt", "r") as file:

    print("\n----- Product Information -----")

    for line in file:
        print(line.strip())
