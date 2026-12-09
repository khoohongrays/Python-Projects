import math
import matplotlib.pyplot as plt
N_0 = int(input("Initial number of undecayed nuclei: "))
t_h = float(input("half-life (seconds): "))
lam = math.log(2) / t_h
t = 0
N = N_0
dt = 0.01
t_list = [0]
N_list = [N_0]
while N > 1:
    N -= lam*N*dt
    t += dt
    t_list.append(t)
    N_list.append(N)
plt.plot(t_list, N_list)
plt.title("Radioactive Decay of sample")
plt.xlabel ("Time (seconds)")
plt.ylabel("Remaining nuclei)")
plt.grid(True)
plt.show()