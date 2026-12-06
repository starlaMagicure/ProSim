from physics import (calc_vel, calc_posn,calc_ftime, gen_trajectory, max_height, calc_range)
import matplotlib.pyplot as plt
speed = 50
angle = 60
height = 1
gravity = 9.81 #earth

vx, vy = calc_vel(speed,angle)


f_time = calc_ftime(vy,height,gravity)
maxi_height = max_height(vy,height,gravity)
trajectory = gen_trajectory(vx,vy,height,gravity)
x_range = calc_range(vx, f_time)
xs = [point["x"] for point in trajectory]
ys = [point["y"] for point in trajectory]

#GRAPH
plt.figure(figsize = (11,6))
plt.plot( xs,ys, label = "Projectile Trajectory", linewidth = 1.5)
plt.scatter( [0,x_range],[height,0], label = "start and landing", zorder = 3)

plt.axhline( maxi_height, linestyle = "--", linewidth = 1, label = f"maximum height is {maxi_height:.2f}m")

plt.title("ProSim - Projectile Simulator")
plt.xlabel("Horizontal dist")
plt.ylabel("Vertical aka height")
plt.legend()
plt.grid(True,alpha = 0.3)
plt.tight_layout()
plt.show()
