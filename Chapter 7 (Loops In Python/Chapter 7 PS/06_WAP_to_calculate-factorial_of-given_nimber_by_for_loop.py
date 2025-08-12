n = int(input("enter the number:"))                 # when we do multiply we initilize product from 1
product = 1
for i in range(1, n+1):
    product = i * product
print(f"factorial of {n} is {product}")
  