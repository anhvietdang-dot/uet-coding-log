a = list(map(int,input().split()))
tong_tich_luy = []
tong = 0
for x in a:
  tong += tong
  tong_tich_luy.append(tong)
print(tong_tich_luy)