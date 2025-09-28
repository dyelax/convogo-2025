from cgi import print_arguments
import numpy as np
from pprint import pprint


# Dummy data
# reports = [[7, 6, 4, 2, 1],
# [1, 2, 7, 8, 9],
# [9, 7, 6, 2, 1],
# [1, 3, 2, 4, 5],
# [8, 6, 4, 4, 1],
# [1, 3, 6, 7, 9]]

# Read data
reports = []
with open("data/aoc-2.txt", 'r') as f:
  reports = [[int(x) for x in line.split()] for line in f.readlines()]


# numpy solution
# reports = np.array(reports)
# n_safe = 0

# jumps = reports[:,:-1] - reports[:,1:]
# jump_signs = np.sign(jumps)
# is_same_sign = np.all(jump_signs == jump_signs[:, 0:1], axis=1)
# no_oob_jump = np.all((np.abs(jumps) > 0) & (np.abs(jumps) < 4),axis=1)
# is_safe = is_same_sign & no_oob_jump

# pythonic solution

jumps = [[r[i+1] - r[i] for i in range(len(r)-1)] for r in reports]
is_same_sign = [all([j == 0 if js[0] == 0 else j / js[0] > 0 for j in js]) for js in jumps]
no_oob_jump = [all([0 < abs(j) < 4 for j in js]) for js in jumps]
is_safe = [iss and noj for iss, noj in zip(is_same_sign, no_oob_jump)]
n_safe = sum(is_safe)
# print(sum(is_safe))

print("PART 2")

d_jumps = [[r[i+2] - r[i] for i in range(len(r)-2)] for r in reports]

is_same_sign_arr = [[j == 0 if js[0] == 0 else j / js[0] > 0 for j in js] for js in jumps]
no_oob_jump_arr = [[0 < abs(j) < 4 for j in js] for js in jumps]
unsafe_jumps = [[(not (iss and noj)) for iss, noj in zip(iss_row, noj_row)] for iss_row, noj_row in zip(is_same_sign_arr, no_oob_jump_arr)]

# pprint(unsafe_jumps)
# pprint(d_jumps)


DAMPENER = 1
# jumps_w_skips = []
# for r, r_jumps, r_d_jumps, r_unsafe_jumps in zip(reports, jumps, d_jumps, unsafe_jumps):
#   new_jumps = []
#   i = 0
#   n_replacements = 0
#   while i < len(r_jumps):
#     if r_unsafe_jumps[i] and n_replacements < DAMPENER and i < len(r_jumps) - 1:
#       new_jumps.append(r_d_jumps[i])
#       n_replacements += 1
#       i += 2
#     else:
#       new_jumps.append(r_jumps[i])
#       i += 1
   
#   jumps_w_skips.append(new_jumps) 

# pprint(jumps_w_skips)

# is_same_sign = [all([j == 0 if js[0] == 0 else j / js[0] > 0 for j in js]) for js in jumps_w_skips]
# no_oob_jump = [all([0 < abs(j) < 4 for j in js]) for js in jumps_w_skips]
# is_safe = [iss and noj for iss, noj in zip(is_same_sign, no_oob_jump)]
# n_safe = sum(is_safe)

# print(is_safe)
# print(n_safe)

def is_jump_same_sign(a, b):
  return b == 0 if a == 0 else b/a > 0

def is_report_safe(r):
  jumps = [r[i+1] - r[i] for i in range(len(r)-1)]
  iss = all([j == 0 if jumps[0] == 0 else j / jumps[0] > 0 for j in jumps])
  nob = all([0 < abs(j) < 4 for j in jumps])
  return iss and nob

n_safe_reports_w_dampener = 0
for r in reports:
  if is_report_safe(r):
    n_safe_reports_w_dampener += 1
    continue

  for skip_i in range(len(r)):
    new_r = r[0:skip_i] + r[skip_i+1:]
    if is_report_safe(new_r):
      n_safe_reports_w_dampener += 1
      break



print(n_safe_reports_w_dampener)