from pathlib import Path
import re
data = Path("./data/aoc-3.txt").read_text()
# data = "xmul(2,4)%&mul[3,7]!@^do_not_mul(5,5)+mul(32,64]then(mul(11,8)mul(8,5))"
# data = "xmul(2,4)%&mul[3,7]!@^don't())not_mul(5,5)do()+mul(32,64]then(mul(11,8)mul(8,5))"

# regex = r'mul\([0-9]+,[0-9]+\)'
regex = r"mul\(([0-9]+),([0-9]+)\)|(do\(\))|(don't\(\))"
matches = re.findall(regex, data)
print(matches)

total  = 0
is_on = True
for x, y, on, off in matches:
  if is_on and off: is_on = False
  if not is_on and on: is_on = True
  if x and y and is_on:
    total  += int(x) * int(y)

print(total)