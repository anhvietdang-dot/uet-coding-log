a = list(map(int,input().split()))
for i in a:
  for j in range(a[1]+1,len(a)):
    if j > i:
      print("Tang")
      break
    break
    elif i > j:
      print("Giam")
      break
    break
    else:
      print("Vo danh")
      break
    break