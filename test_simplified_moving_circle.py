"""
This is a simplified case where we simply try to find the angle phi at which
an agent "a" going at speed "va" would need to go to intercept an evader "e"
going at speed "ve", given an initial position for both of those.
Both are going in a straight line. The evader's trajectory has a heading
of theta.
"""

import numpy as np
from math import sqrt, atan, sin, cos, pi, acos
import matplotlib.pyplot as plt

xa0 = 0
ya0 = 0
va = 2

xe0 = 4
ye0 = 1
ve = 1
theta = 300*pi/180

assert va > ve, "The attacker must be faster than the escaper."

b = va*(xe0 - xa0)
a = -va*(ye0 - ya0)
d = ve*(xe0 - xa0)*sin(theta) - ve*(ye0 - ya0)*cos(theta)
phi = acos( d*np.sign(a)/sqrt(a**2 + b**2) ) - atan(-b/a)
ti = (xe0 - xa0)/(va*cos(phi) - ve*cos(theta))

t = np.linspace(0,ti,10)

traj_a_x = xa0 + va*cos(phi)*t
traj_a_y = ya0 + va*sin(phi)*t

traj_e_x = xe0 + ve*cos(theta)*t
traj_e_y = ye0 + ve*sin(theta)*t

plt.plot(traj_a_x, traj_a_y, "b")
plt.plot(traj_e_x, traj_e_y, "g")

plt.axis("equal")
plt.show()
