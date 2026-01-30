x = int(input("x = "))
y = int(input("y = "))
z = int(input("z = "))

if x % y == 0 and y % z == 0:
    x += 1
    y += 1
    z += 1
else:
    x = 0
    y = 0
    z = 0

print("Нәтиже:")
print("x =", x)
print("y =", y)
print("z =", z)
