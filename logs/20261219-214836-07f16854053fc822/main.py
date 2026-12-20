a = int(input())
if a <= 50:
  a = a * 1500
  print(f"{a}")
elif 51 <= a <= 100:
  a = 50 * 1500 + (a - 50) * 2000
  print(f"{a}")
elif a > 100:
  a = 50 * 1500 + 50 * 2000 + (a - 100) * 3000
  print(f"{a}")