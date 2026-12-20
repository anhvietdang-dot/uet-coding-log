x = float(input())
phan_nguyen = int(x)
phan_thap_phan = x - phan_nguyen
if phan_thap_phan == 0:
  lam_tron_len = phan_nguyen
  lam_tron_xuong = phan_nguyen
elif x > 0:
  lam_tron_len = phan_nguyen +1
  lam_tron_xuong = phan_nguyen 
else:
  lam_tron_len = phan_nguyen
  lam_tron_xuong = phan_nguyen - 1

if phan_thap_phan >= 0.5:
  gan_nhat = phan_nguyen + 1
elif phan_thap_phan <= -0.5:
  gan_nhat = phan_nguyen -1
else:
  gan_nhat = phan_nguyen

print(lam_tron_len, lam_tron_xuong, gan_nhat)