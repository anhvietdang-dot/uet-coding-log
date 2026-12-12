def factorial(n: int):
  if n==0:
    return 1
  else:
    for i in range(1,n):
      n *= i
    return n
  

n = int(input())
print(factorial(n))
