def solve_humidifier(input_str: str) -> str:
lines = input_str.strip().split()
n = int(lines[0])
data = list(map(int, lines[1:]))


water = 0
prev_t = 0


for i in range(0, 2 * n, 2):
t = data[i]
v = data[i + 1]


dt = t - prev_t
water = max(0, water - dt)
water += v
prev_t = t


return str(water)