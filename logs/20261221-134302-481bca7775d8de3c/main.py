def hamming_distance(x: int, y: int) -> int:
  count = 0
  while x%2 != y%2:
    count +=1
  x//2
  y//2
  return count

x, y = map(int, input().split())
print(hamming_distance(x, y))