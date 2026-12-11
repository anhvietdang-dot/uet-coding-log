a = input().split()
d = {}
key, value = item.split(":",1)
if key not in d:
  d[key]=[]
d[key].append(value)
print(d)
  