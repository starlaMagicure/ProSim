import unittest
from physics import (calc_vel, calc_posn,calc_ftime, gen_trajectory, max_height, calc_range, inst_vel)
speed = 20
angle = 45
height = 1
gravity = 9.81 #earth



vx, vy = calc_vel(speed,angle)

f_time = calc_ftime(vy,height,gravity)
maxi_height = max_height(vy,height,gravity)
trajectory = gen_trajectory(vx,vy,height,gravity)
x_range = calc_range(vx, f_time)
peak_t = vy/gravity

print("flight time",round(f_time,3))
print("total trajectory points", len(trajectory))
print("first point", trajectory[0])
print("mid point", trajectory[50])
print("last point", trajectory[-1])
print("range is", round(x_range,3))
print("max height is", round(maxi_height,3))
print("Launch velocity: ", inst_vel(vx,vy,gravity,0))
print("velocity at peak: ", inst_vel(vx,vy,gravity,peak_t))
print("velocity at landing: ", inst_vel(vx,vy,gravity,f_time))

print("Exact flight time:", repr(f_time))
print("Landing vy:", vy - gravity * f_time)