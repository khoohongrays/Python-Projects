import math
import random
import matplotlib.pyplot as plt

N = int(input("Number of collisions: "))
L = 1
x = 0
x_list = [0]
y = 0
y_list = [0]
override_count = 0
k = 0
wall_hit = "0"
w = 0.5 * float(input("Length of square container: "))
for i in range(N):
    if override_count == 1:
        if wall_hit == "x":
            x += L * math.cos(math.pi - k)
            y += L * math.sin(math.pi - k)
        elif wall_hit == "y":
            y += L * math.sin(2*math.pi - k)
            x += L * math.cos(2*math.pi -k)
        elif wall_hit == "xy":
            x += L * math.cos(math.pi + k)
            y += L * math.sin(math.pi + k)
        x_list.append(x)
        y_list.append(y)
        override_count -= 1
    else:
        theta = random.uniform(0,2*math.pi)
        x += L*math.cos(theta)
        y += L*math.sin(theta)
        if abs(x) > w and abs(y) > w:
            override_count = 2
            k = theta
            if x > 0 and y > 0:
                x = w
                y = w
                x_list.append(x)
                y_list.append(y)
            elif x > 0 and y < 0:
                x = w
                y = -w
                x_list.append(x)
                y_list.append(y)
            elif x < 0 and y > 0:
                x = -w
                y = w
                x_list.append(x)
                y_list.append(y)
            else:
                x = -w
                y = -w
                x_list.append(x)
                y_list.append(y)
            override_count -= 1
            wall_hit = "xy"
        elif abs(x) > w:
            override_count = 2
            k = theta
            if x < 0:
                x = -w
                y = y_list[-1] + (-w - x_list[-1]) * math.tan(theta)
            elif x > 0:
                x = w
                y = y_list[-1] + (w - x_list[-1]) * math.tan(theta)
            x_list.append(x)
            y_list.append(y)
            override_count -= 1
            wall_hit = "x"
        elif abs(y) > w:
            override_count = 2
            k = theta
            if y < 0:
                y = -w
                x = x_list[-1] + (-w - y_list[-1]) * (1 / math.tan(theta))
            elif y > 0:
                y = w
                x = x_list[-1] +     (w - y_list[-1]) * (1 / math.tan(theta))
            y_list.append(y)
            x_list.append(x)
            override_count -= 1
            wall_hit = "y"
        else:
            x_list.append(x)
            y_list.append(y)

x_T = x_list[-1]
y_T = y_list[-1]
L_T = math.sqrt(x_T**2 + y_T**2)
print(f"Final displacement of particle = {L_T:.2f}")

plt.plot([-w, w, w,-w, -w], [-w, -w, w, w, -w], color="black", linewidth=2, label="container")
plt.plot(x_list, y_list, label="Path")
plt.scatter([0], [0], color="green", label="start", zorder=10)
plt.scatter([x_T], [y_T], color="red", label="end", zorder=10)
plt.legend()
plt.grid(True)
plt.show()