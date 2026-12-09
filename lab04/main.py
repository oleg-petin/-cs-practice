import sys
from stats import average_by_city, read_valid, warmest_city

lines = sys.stdin.read().splitlines()

r= read_valid(lines)
av =  average_by_city(r)
v_c = len(r)
e_c =sum(1 for line in  lines if line == "")
s_c  = len(lines) -  v_c  - e_c

print(v_c)
print(s_c)
if r:
    city = warmest_city(r)
    print(f"{av[city]:.1f}")
else:
    print("0.0")

