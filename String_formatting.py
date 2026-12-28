# name = "John"
# print("Hello, %s!" % name)

# age = 23

# print("%s is %d years old." % (name, age))

# mylist = [1, 2, 3]
# print("A List: %s" % mylist)

# Hex = 16
# print("Hex: %x / %X" % (Hex, Hex))

data = ("John", "Doe", 53.44)
format_string = "Hello"

print(
    "%s %s %s. Your current balance is %s." % (format_string, data[0], data[1], data[2])
)
