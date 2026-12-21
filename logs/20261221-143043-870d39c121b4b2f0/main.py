n = int(input())
count = 0
for i in range(2,n):
  for j in range(2, i+1):
    if i%j == 0:
      count += 1
print(count)
    