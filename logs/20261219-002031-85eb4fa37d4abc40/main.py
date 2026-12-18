n = int(input())
dsach = []
for i in range(n):
  dsach.append(input())
vi_tri = dsach.index("Nemo")
if vi_tri == 0:
  name1=dsach[n-1]
else:
  name1=dsach[vi_tri -1]
if vi_tri ==n-1:
  name2 = dsach[0]
else:
  name2 = dsach[vi_tri +1]
print(name1, "and", name2)