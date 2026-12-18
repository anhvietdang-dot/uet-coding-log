def selection_sort(arr):
  n = len(arr)
  for i in range(n-1):
    nho_nhat=i
    for j in range(i+1, n):
      if arr[j]<arr[nho_nhat]:
        nho_nhat=j
    if nho_nhat != i:
      arr[i], arr[nho_nhat]=arr[nho_nhat], arr[i]
  return arr
arr = list(map(int,input().split()))
print(*selection_sort(arr))