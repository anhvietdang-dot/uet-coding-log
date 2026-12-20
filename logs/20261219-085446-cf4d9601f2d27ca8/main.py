
dap_an = []
for i in ["A", "B", "C", "D"]:
  n = input().strip()
  dap_an.append((n.lower(), i))
dap_an.sort()
sap_xep = []
for n, i in dap_an:
  sap_xep.append(i)
print(*sap_xep)