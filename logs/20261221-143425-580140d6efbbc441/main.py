n = int(input())
count = 0
for i in range(2,n):
  for j in range(2, i+1):
    for d in range(2, j+1):
      if j%d == 0:
        break
    if i%j == 0:
      count += 1
print(count)
    