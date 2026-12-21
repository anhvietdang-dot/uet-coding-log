n, m = map(int,input().split())
if m<=1 or n<=1:
  print("false")
else:
 tong = 0
 for i in range(2, n):
   if n%i==0:
     tong += i
 if tong == m:
   print("true")
 else:
   print("false")