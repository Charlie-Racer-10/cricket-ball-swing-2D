#Inspired by Dr Sam Grimshaw's paper and masterclass lecture I attended
#"A review and reassessment of the aerodynamics of cricket ball swing"

import numpy as np
import matplotlib.pyplot as plt

#Create trajectory object containing all initial conditions

#mass = mass of cricket ball
#area = referencial or cross-sectional area of ball
#rho = air density (normally 1.225 kg/m^3)
#Cs = swing coefficient 

class Trajectory:
    def __init__(self, mass, area, rho, Cs):
        self.mass = mass
        self.area = area
        self.rho = rho
        self.Cs = Cs

#Equation for plotting the trajectory:
#Assume speed is constant in x-direction
#y = ((rho*Cs*area)/(4*mass)) * x^2

    def equation(self):
        x=np.arange(0,21,0.1)
        m = -0.01 
        c = 0.23
        angle = np.arctan(m)
        y = (((self.rho)*(self.area)*(self.Cs))/(4*(self.mass)))*(x**2)
        xTrans = (x*np.cos(angle)) - (y*np.sin(angle))
        yTrans = (x*np.sin(angle)) + (y*np.cos(angle))
        return (xTrans), (yTrans + c)

fig, ax = plt.subplots()

#Multiple balls with different swing coefficients or other variables

ball0 = Trajectory(0.160, 0.004, 1.225, 0)
ball1 = Trajectory(0.160, 0.004, 1.225, 0.05)
ball2 = Trajectory(0.160, 0.004, 1.225, 0.1)
ball3 = Trajectory(0.160, 0.004, 1.225, 0.15)
ball4 = Trajectory(0.160, 0.004, 1.225, 0.2)
ball5 = Trajectory(0.160, 0.004, 1.225, -0.1)

#Plot the multiple trajectories of cricket ball swings

balls = [ball0, ball1, ball2, ball3, ball4, ball5]

for ball in balls:
    x_ball, y_ball = ball.equation()
    ax.plot(x_ball, y_ball, label=f"Cs = {ball.Cs}")

ax.set_aspect("equal")
ax.set_xlim(0,20)
ax.set_ylim(-1.5,1.5)

ax.set_title("Cricket Ball Swing Trajectories Determined by Swing Coefficients")

fig.legend()

plt.show()
