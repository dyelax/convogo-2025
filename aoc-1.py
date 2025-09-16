
# a = [3, 4, 2, 1, 3, 3]
# b = [4, 3, 5, 3, 9, 3]

a = []
b = []
with open("data/aoc-1.csv", "r") as f:
  for line in f.readlines():
    a_, b_ = line.split("   ")
    a.append(int(a_))
    b.append(int(b_))


a_sorted = sorted(a)
b_sorted = sorted(b)
# print(a_sorted)
# print(b_sorted)

diff = 0
for (x, y) in zip(a_sorted, b_sorted):
  diff += abs(x-y)

print(diff)


print("Part 2")

total, a_i, b_i = 0, 0, 0
while a_i < len(a_sorted):
  a_ = a_sorted[a_i]
  a_count = 1
  while a_i < (len(a_sorted) - 1) and a_sorted[a_i+1] == a_:
    a_count += 1
    a_i += 1

  a_i += 1

  b_count = 0
  
  while b_i < len(b_sorted) and b_sorted[b_i] <= a_:
    b_ = b_sorted[b_i]
    if (b_ == a_):
      b_count += 1
    b_i += 1

  val = a_ * a_count * b_count
  print(a_, a_count, b_count, val)
  total += val

print("total", total)