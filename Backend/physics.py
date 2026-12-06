import math

#Refer formula sheet for physics formulae

def calc_vel(speed,angle):
    #splitting velocity into its horizontal nd vertical components. initial speed in m/s and launch angle in degrees.
    angle_rad = math.radians(angle)
    vx = speed*math.cos(angle_rad)
    vy = speed* math.sin(angle_rad)

    return vx,vy

def calc_posn(vx, vy, height, gravity, time):
    #projectile's position at given time
    x = vx*time
    y= height + (vy*time) - (0.5*gravity*time**2)
    return x,y

def calc_ftime(vy, height, gravity):
    #calculates time of projectile i.e. how long till ground 
    fl_time = (vy+math.sqrt(vy**2 + 2*gravity*height))/gravity
    return fl_time

def gen_trajectory(vx,vy,height,gravity,samples= 100):
    #whole trajectory coordinates,etc
    fl_time = calc_ftime(vy,height, gravity)

    trajectory = []
    for i in range(samples):
        time = fl_time*i/(samples-1)
        x,y = calc_posn(vx,vy,height,gravity,time)
        vx_rn,vy_rn, speed= inst_vel(vx,vy,gravity,time)
        trajectory.append({"time":round(time,3),
                            "x": round(x,3),
                            "y": round(y,3),
                            "vx":round(vx_rn,3),
                            "vy":round(vy_rn,3),
                            "speed":round(speed,3)}) 
    return trajectory

def max_height(vy,height,gravity):
    #Maximum height of projectile
    max_height= height+(vy**2/(2*gravity))
    return max_height

def calc_range(vx,fl_time):
    #maximum horizontal distance i.e. how far from intial point it lands
    x_range = vx*fl_time 
    return x_range  

def inst_vel(vx,vy,gravity,time):
    #Calcultate instantenous velocities at a given time (both components)
    vx_rn = vx
    vy_rn = vy - gravity*time
    resultant_vel = math.sqrt(vx_rn**2 + vy_rn**2)
    return vx_rn,vy_rn,resultant_vel


