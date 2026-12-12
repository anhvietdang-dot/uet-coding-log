a = list(map(int,input().split()))
for i in a:
  for j in range(i+1,len(a)):
    if j > i:
      print("Tang")
      break
    elif i > j:
      print("Giam")
      break
    else:
      print("Vo danh")
      break