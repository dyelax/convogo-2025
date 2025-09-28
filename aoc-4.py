from pathlib import Path
import re
data = Path("./data/aoc-4.txt").read_text()
# data = """MMMSXXMASM
# MSAMXMSMSA
# AMXSXMAAMM
# MSAMASMSMX
# XMASAMXAMM
# XXAMMXXAMA
# SMSMSASXSS
# SAXAMASAAA
# MAMMMXMMMM
# MXMXAXMASX"""
# data = """XMAS"""

lines = data.splitlines()
n_cols = len(lines[0])
n_rows = len(lines)
print(lines, n_rows, n_cols)

total = 0

def check(r, c, dr, dc, search_str="XMAS"):
  # print(r, c, search_str, search_str=="")
  if search_str == "": return 1
  if r < 0 or r >= n_rows or c < 0 or c >= n_cols: return 0
  
  if search_str[0] == lines[r][c]:
    return check(r+dr,c+dc,dr,dc,search_str[1:])
  return 0

for r in range(n_rows):
  for c in range(n_cols):
    total += check(r,c,-1,-1)
    total += check(r,c,0,-1)
    total += check(r,c,1,-1)
    total += check(r,c,1,0)
    total += check(r,c,1,1)
    total += check(r,c,0,1)
    total += check(r,c,-1,1)
    total += check(r,c,-1,0)

print(total)


def check_x_mas(r,c):
  if r == 0 or r == n_rows-1 or c == 0 or c == n_cols - 1: return 0

  conditions = [
    lines[r][c] == "A",
    (lines[r-1][c-1] == "M" and lines[r+1][c+1] == "S") or (lines[r-1][c-1] == "S" and lines[r+1][c+1] == "M"),
    (lines[r+1][c-1] == "M" and lines[r-1][c+1] == "S") or (lines[r+1][c-1] == "S" and lines[r-1][c+1] == "M")
  ]
  if all(conditions):
    return 1
  return 0

total_2 = 0
for r in range(n_rows):
  for c in range(n_cols):
    total_2 += check_x_mas(r,c)

print(total_2)