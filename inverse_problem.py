import numpy as np
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D
from matplotlib.animation import ArtistAnimation





def turn_around_y(point,angle):
    return np.array([[np.cos(angle),0,np.sin(angle)],
                    [0,1,0],
                    [-np.sin(angle),0,np.cos(angle)]]) @ np.array(point)
def turn_around_z(point,angle):
    return np.array([[np.cos(angle),-np.sin(angle),0],
                    [np.sin(angle),np.cos(angle),0],
                    [0,0,1]]) @ np.array(point)
def getxyz2(d1_,a2_,theta0,theta1):
    x2 = a2_ * np.cos(theta1)
    y2 = a2_ * np.sin(theta1) + d1_
    p2 = turn_around_z([x2,0,y2],theta0)
    return p2

def distance(x,y):
    return np.sqrt((x[0]-y[0])**2 + (x[1]-y[1])**2 + (x[2]-y[2])**2)

def get_alpha_to_zero(point):
    if point[0]!= 0:
        alpha_0 = np.arctan(np.fabs(point[1]/ point[0]))
        if point[1] == 0:
            return np.pi
    elif point[1]> 0:
        alpha_0 = np.pi/2
    else:
        alpha_0 = 3*np.pi/2

    
    if point[0] < 0 and point[1] > 0:
        return np.pi - alpha_0
    if point[0] < 0 and point[1] < 0:
         return np.pi +  alpha_0
    if point[0] > 0 and point[1] < 0:
         return 2*np.pi - alpha_0
    
    return alpha_0





def get_thets(G_point,a2,d1,d4,d6):
    alpha_0 = get_alpha_to_zero(G_point)

    beta_0 = 0
    counter = 0
    while True:

        vec_xyz4 = [0,0,d6]
        rotate1_vec_xyz4 = turn_around_y(vec_xyz4,beta_0)
        rotate2_vec_xyz4 = turn_around_z(rotate1_vec_xyz4,alpha_0)


        xyz4 = [G_point[0]+rotate2_vec_xyz4[0],G_point[1]+rotate2_vec_xyz4[1],G_point[2]+rotate2_vec_xyz4[2]]

        dist = distance(xyz4,[0,0,a2])

        counter +=1
        if counter >= 180:
            break
        if dist <= a2+d4:
            break
        beta_0 = -np.pi * counter/180
    theta_3 =  np.pi - np.arccos((a2**2 + d4**2 - dist ** 2)/(2*a2*d4)) 
    pr = np.arcsin((xyz4[2] - d1)/dist)
    theta_2 = np.arccos((a2**2 - d4**2 + dist ** 2)/(2*a2*dist)) + pr
    xyz2 = getxyz2(d1,a2,alpha_0,theta_2)
    norm46 = [xyz4[0]-G_point[0],xyz4[1]-G_point[1],xyz4[2]-G_point[2]]
    norm42 = [xyz4[0]-xyz2[0],xyz4[1]-xyz2[1],xyz4[2]-xyz2[2]]
    skal = norm46[0] * norm42[0] + norm46[1] * norm42[1] + norm46[2] * norm42[2]
    len42 = np.sqrt(norm42[0]**2 + norm42[1]**2 + norm42[2]**2)
    len46 = np.sqrt(norm46[0]**2 + norm46[1]**2 + norm46[2]**2)
    theta_4 = np.arccos((skal)/(len42 * len46))
    return [alpha_0,theta_2,-theta_3,theta_4-np.pi],xyz2,xyz4


# a2 = 30
# d1 = 30
# d4 = 60
# d6 = 30
# G_point = [10,100,30]

# #thets = get_thets(G_point,a2,d1,d4,d6)
# thets = [0,-np.pi/8,-np.pi/8,-np.pi/8]
# x1 = 0
# y1 = d1

# x2 = a2 * np.cos(thets[1])
# y2 = a2 * np.sin(thets[1]) + y1
# plt.plot([0,x1],[0,y1], color='blue')
# plt.plot([x1,x2],[y1,y2], color='blue')
# x3 = d4 * np.cos(thets[2] + thets[1]) + x2
# y3 = d4 * np.sin(thets[2] + thets[1]) + y2
# plt.plot([x2,x3],[y2,y3], color='blue')
# x4 = d6 * np.cos(thets[2] + thets[1] + thets[3]) + x3
# y4 = d6 * np.sin(thets[2] + thets[1] + thets[3]) + y3
# plt.plot([x3,x4],[y3,y4], color='blue')

# plt.show()
