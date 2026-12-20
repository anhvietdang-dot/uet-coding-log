n = input().strip()
if 'A' <= n <= 'Z':
  print("UPPER")
elif 'a' <= n <= 'z':
  print("LOWER")
elif '0' <= n <= '9':
  print("DIGIT")
else:
  print("OTHER")