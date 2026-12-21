n = int(input())
so_luong_uoc_chan = 0
for i in range(n, 1, -1):
  if n%i==0:
    if i%2==0:
      so_luong_uoc_chan += 1

print(so_luong_uoc_chan)