d = {}
a = list(map(int,input().split()))
for i in range(0,len(a),2):
  d[a+1]=d[a]
print(d)