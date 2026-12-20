a, b = map(int,input().split())
if b == 0:
    print("No")
elif a % b == 0:
    print("Yes")
else:
    print("No")