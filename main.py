import math

print("FRACTAL DIMENSION CALCULATOR\n")

scale = int(input("Scale factor (What side length is divided with): 1/"))
mass = int(input("Mass (Amount of divisions in length, area, volume, etc.): 1/"))

calc = math.log(mass) / math.log(scale)

print(f"\nFractal dimension: {calc}")
print(f"{scale} to the power of {calc} is {mass}")