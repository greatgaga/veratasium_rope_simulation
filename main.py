from numpy import *
import matplotlib.pyplot as plt

# !!! ALL OF VALUES HERE ARE IN SI UNITS !!!

AIR_DENS = 1.225     # air density
C_d =  1.17          # drag coefficient
g = 9.81             # gravity const. on Earth
v = 35               # constant velocity of the helicopter/chain
a = 0.02             # one dimension of one link
b = 0.02             # another dimension of one link
m = 0.027            # mass of one link

num_of_links = 750    # number of links in the chain

def calc_Fr(A):
    return 1 / 2 * AIR_DENS * A * C_d * v**2

def calc_Fg_i():
    return m * g

# highest link in the 'chain' has the biggest index
def calc_Fg(index):
    return index * calc_Fg_i() # total gravitatonal force of decending links on the link

def calc_F_uplift(index):
    return calc_Fg(index) + calc_Fg_i()

F_uplift = calc_Fg_i() * num_of_links

# calculating alpha through dummy 

angles = [pi / 4] * num_of_links

for i in range(7):
    accumulated_drag = 0
    accumulated_gravity = 0

    for j in range(len(angles)):
        accumulated_gravity += calc_Fg_i()
        
        A_wind = (b**2) * sin(angles[j])
        F_drag = calc_Fr(A_wind)

        accumulated_drag += F_drag

        angles[j] = arctan(accumulated_gravity / accumulated_drag)

#print(angles)

plt.plot(0, 0, marker='^', color='red', markersize=12, label='Helicopter')

last_point = [0, 0]

for i in range(num_of_links):
    start_cords = [last_point[0], last_point[1]] 

    end_cords = [-(cos(angles[i]) * b + last_point[1]), -(sin(angles[i]) * a + last_point[0])]

    plt.plot([start_cords[0], end_cords[0]], [start_cords[1], end_cords[1]], color='black', linewidth=0.6)

plt.axis('equal')

plt.title("Veritasium Helicopter Cable Simulation", fontsize=14)
plt.xlabel("Horizontal Distance (meters)")
plt.ylabel("Vertical Distance (meters)")
plt.grid(True, linestyle='--', alpha=0.5)
plt.legend()

plt.show()