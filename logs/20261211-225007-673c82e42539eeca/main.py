a = list(map(int,input().split()))
k = int(input())
ket_qua = []
n = len(a)
for i in range(n):
  for j in range(i+1,n):
    if a[i]+a[j]==k:
      cap = (a[i], a[j])
      if cap not in ket_qua:
        ket_qua.append(cap)
ket_qua.sort()
print(ket_qua)