n, m = map(int,input().split())
if m<=1 and n<=1:
  print("false")

elif:
 tong = 0
 for i in range(1, n):
   if n%i==0:
     tong += i
 if tong == m:
   print("true")
 else:
   print("false")
else:
  print("false")