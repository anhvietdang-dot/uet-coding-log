a = input().strip()
dap_an = []
for i in ["A", "B", "C", "D"]:
  dap_an.append((a.lower(), i))
dap_an.sort()
sap_xep = []
for a, i in dap_an:
  sap_xep.append(i)
print(*sap_xep)