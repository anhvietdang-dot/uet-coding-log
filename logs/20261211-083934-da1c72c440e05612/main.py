a = input().split()
d = {}
for item in a:
 key, value = item.split(":",1)
 if key not in d:
   d[key]=[]
 d[key].append(value)
print(d)
  