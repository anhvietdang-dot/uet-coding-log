def hamming_distance(x: int, y: int) -> int:
  return bin(x: int, y: int).count('s')
x, y = map(int, input().split())
print(hamming_distance(x, y))