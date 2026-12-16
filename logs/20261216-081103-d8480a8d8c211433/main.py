def fib(n: int) -> int:
  a = 0
  b = 1
  for i in range(0, n+1):
    a, b = b, a+b
    return b


n = int(input())
print(fib(n))