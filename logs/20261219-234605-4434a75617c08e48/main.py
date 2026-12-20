n = int(input())
for i in range(n, 1, -1):
 if n % i == 0:
      for a in range (2, int(i ** 0.5) +1):
        if i % a == 0:
            break
      else:
        print(i)
        break
    