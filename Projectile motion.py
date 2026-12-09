import math
print("Welcome to projectile motion simulator")
u = float(input("Initial velocity (m/s) = "))
theta = float(input("angle (degrees) = "))
dt = float(input("time increment (seconds) = "))
A = theta * math.pi / 180
u_x = u * math.cos(A)
u_y = u * math.sin(A)
T = (u_y * 2) / 9.81
H = (u_y**2) / (2*9.81)
R = u_x * T
print(f"Total Flight Time = {T:.2f}s")
print(f"Maximum Height = {H:.2f}m")
print(f"Range = {R:.2f}m")
t = 0
while t <= T:
    print(f"t = {t:.2f}s, x = {(u_x * t):.2f}m and y = {(u_y*t - (9.81/2)*t**2):.2f}m")
    t += dt