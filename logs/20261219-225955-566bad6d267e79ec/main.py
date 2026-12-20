n = input().strip()
if 'A' <= n <= 'Z':
  print("UPPER")
elif 'a' <= n <= 'z':
  print("LOWWER")
elif '0' <= n <= '9':
  print("DIGIT")
else:
  print("OTHER")