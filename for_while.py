# USE OF FOR LOOP
num = 5
fact = 1

for i in range(1, num + 1):
    fact = fact * i

print("Factorial of", num, "is:", fact)


#USE OF WHILE LOOP
num = 5
fact = 1
i = 1

while i <= num:
    fact = fact * i
    i += 1

print("Factorial of", num, "is:", fact)
