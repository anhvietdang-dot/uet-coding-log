n = int(input())
count = 0
for i in range(2,n):
  for j in range(2, int(i**0,5)+1):
    for d in range(2, int(j**0,5)+1):
      if j%d == 0:
        break
    if i%j == 0:
      count += 1
print(count)
    