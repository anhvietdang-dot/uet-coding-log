a = list(map(int,input().split()))
for i in a:
  for j in range(i+1,len(a)):
    if j > i:
      print("Tang")
    elif i > j:
      print("Giam")
    else:
      print("Vo danh")