t = tuple(map(int,input().split()))
k = int(input())
t = t[k:] + t[:k]
print(t)