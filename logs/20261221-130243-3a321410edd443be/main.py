n = int(input())
if n<=1:
  print("Khong ton tai k")
else:
  s = 0
  k = 0
  while s + (k+1)<n:
    k +=1
    s +=k
print(k ,s, end=" ")