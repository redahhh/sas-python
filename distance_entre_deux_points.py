import math
x1 =float(input("donnez moi le premier point x1:"))
y1 = float(input("y1"))
x2 = float(input("x2"))
y2 = float(input("y2"))
distance=(x2-x1)**2+(y2-y1)**2
d=math.sqrt(distance)
print(f"la distance entre les deux points est:{d:.2f}")