n, m = map(int,input().split())
tong = 0
for i in range(1, n):
  if n%i==0:
    tong += i
if tong == m:
  print("True")
else:
  print("False")