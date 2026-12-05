# cricket-ball-swing-2D
Developed a simple 2D object-oriented Python simulation translating aerodynamic swing equations into multi-trajectory plots across varying swing coefficients. 

This project was inspired by a masterclass I attended at Girton College, University of Cambridge, where I participated in the engineering taster session and met Dr. Sam Grimshaw for the first time. One of the topics he covered in the session was cricket ball swing aerodynamics. This project aimed at producing a plan view of cricket ball swing trajectories with a simplified model of what Dr. Sam Grimshaw and Aaron Briggs talks about in his paper "A review and reassessment on the aerodynamics of cricket ball swings". 

In order for swing to occur, there must be a sideways force to act on the ball and cause it to accelerate sideways. This sideways displacement can be represented as:

$$ s=\frac{1}{2}at^2 $$

Substituting Newton's second law into the equation thus gives us:

$$ s=\frac{F}{2m}t^2 $$

Since there is a constant forward velocity of the ball, $t=\frac{l}{v}$ where $l$ is the distance bowled. The sideways force, $F$, can also be written as $F=\frac{1}{2}\rho Av^2C_s$. Substituting both values into the displacement formula gives:

$$ s=\frac{\rho Av^2C_s}{4m}\times\frac{l^2}{v^2} $$

Rearranging and simplifying thus gives us:

$$ s=\frac{\rho AC_s l^2}{4m} $$

This holds an interesting property of cricket ball swings: the sideways displacement of the cricket ball does not directly depend on the forward velocity of the bowled cricket ball. Rather it depends on the distance bowled squared as well as the swing coefficient $C_s$. the swing coefficient itself also depends on:
Ball speed, Ball orientation, Ball condition, "Turbulence" in the air.

Here are some some trajectories formed with different swing coefficients:

<img width="1193" height="251" alt="Screenshot 2026-12-05 at 19 00 07" src="https://github.com/user-attachments/assets/deaebb47-7734-427d-b53d-83030ed3db42" />
<img width="128" height="141" alt="Screenshot 2026-12-05 at 19 00 25" src="https://github.com/user-attachments/assets/b04c88e8-dec2-4d7d-a55f-3344236db181" />


I plan on developing this project further in a different repository, this time as an AQA Extended Project Qualification Artefact project.

This project was created using Python, NumPy and Matplotlib.
