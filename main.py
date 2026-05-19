b,e = input("Base Exponent: ").split()
b = float(b); e = int(e)
r = 1
for _ in range(e): r *= b
print(r)