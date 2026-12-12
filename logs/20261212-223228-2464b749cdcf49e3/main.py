s = input().strip()
k = int(input())
ket_qua = {}
for key in d:
  if d[key] > k:
    ket_qua[key]=d[key]
print(ket_qua)
      