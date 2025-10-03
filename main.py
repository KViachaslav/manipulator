import numpy as np
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D
from matplotlib.animation import ArtistAnimation
from inverse_problem import get_thets
fig = plt.figure()
ax = fig.add_subplot(111, projection='3d')


#theta = [1.2793395323170296, 0.40232449184575336,   1.373442676052802,    0,    -0.8439057125244847,    0]

a2 = 30
alpha1 = np.pi/2
alpha3 = np.pi/2
alpha4 = -np.pi/2
alpha5 = np.pi/2
d1 = 30
d4 = 60
d6 = 30

num_frames = 30 

delta = np.linspace(-90,  90, num_frames)
def turn_around_x(point,angle):
    return np.array([[1,0,0],
                    [0,np.cos(angle),-np.sin(angle)],
                    [0,np.sin(angle),np.cos(angle)]]) @ np.array(point)
def turn_around_y(point,angle):
    return np.array([[np.cos(angle),0,np.sin(angle)],
                    [0,1,0],
                    [-np.sin(angle),0,np.cos(angle)]]) @ np.array(point)
def turn_around_z(point,angle):
    return np.array([[np.cos(angle),-np.sin(angle),0],
                    [np.sin(angle),np.cos(angle),0],
                    [0,0,1]]) @ np.array(point)

def get_lines(d1_,d4_,d6_,a2_,theta_):
    lines = []
    x1 = 0
    y1 = d1

    x2 = a2 * np.cos(theta_[1])
    y2 = a2 * np.sin(theta_[1]) + y1
    
    x3 = d4 * np.cos(theta_[2] + theta_[1]) + x2
    y3 = d4 * np.sin(theta_[2] + theta_[1]) + y2
    
    x4 = d6 * np.cos(theta_[2] + theta_[1] + theta_[4]) + x3
    y4 = d6 * np.sin(theta_[2] + theta_[1] + theta_[4]) + y3
    
    p1 = turn_around_z([x1,0,y1],theta_[0])
    p2 = turn_around_z([x2,0,y2],theta_[0])
    p3 = turn_around_z([x3,0,y3],theta_[0])
    p4 = turn_around_z([x4,0,y4],theta_[0])


    line1, = ax.plot([0,p1[0]], [0,p1[1]], [0,p1[2]], color='black')
    line2, = ax.plot([p1[0],p2[0]], [p1[1],p2[1]], [p1[2],p2[2]], color='black')
    line3, = ax.plot([p2[0],p3[0]], [p2[1],p3[1]], [p2[2],p3[2]], color='black')
    line4, = ax.plot([p3[0],p4[0]], [p3[1],p4[1]], [p3[2],p4[2]], color='black')
    lines.append(line1) 
    lines.append(line2) 
    lines.append(line3) 
    lines.append(line4) 
    
    return lines,p4

frames = []
N = 100
a = 100
b = 50 

theta = np.linspace(0, 2 * np.pi, N)
ss = np.linspace(0, 18 * np.pi, N)
zz = [15*np.sin(s) + 30 for s in ss]

x = a * np.cos(theta)
y = b * np.sin(theta)

for i in range(N):
    point = [x[i],y[i],zz[i]]

    thets,dot2,dot4 = get_thets(point,a2,d1,d4,d6)

    lines,p4 = get_lines(d1,d4,d6,a2,[thets[0],thets[1],thets[2],0 ,thets[3],0])
    lines.append(ax.scatter(dot4[0],dot4[1],dot4[2], color='red'))
    lines.append(ax.scatter(dot2[0],dot2[1],dot2[2], color='red'))
    lines.append(ax.scatter(point[0],point[1],point[2], color='red'))
    l, = ax.plot(x,y,zz, color='red')
    lines.append(l)
    frames.append(lines)

    ax.set_xlim(-100, 100)
    ax.set_ylim(-100, 100)
    ax.set_zlim(0, 200)

ani = ArtistAnimation(fig, frames, interval=50, blit=False)
ani.save('pipec2.gif', writer='imagemagick')
plt.show()