from vpython import *
import numpy as np

INITIAL_SPEED = 0.94    
FRICTION = 0.27 
SPIN_FREQ = 20          
SPIN_DIR = 1            

g = 9.81
m = 0.046                
R = 0.0214              
K = 0.383               
D = 0.0077               
Ds = 0.00184            
dt = 0.002
CARPET_TOP = 0.0

scene = canvas(
    title='Spinning Ball Drift Motion - Correct Rolling',
    width=1500,
    height=850,
    background=color.gray(0.12)
)

scene.camera.pos = vector(0.55, 1.05, 0.75)
scene.camera.axis = vector(0.25, -1.0, -0.75)
scene.center = vector(0.38, 0.03, 0.02)
scene.range = 0.75

carpet = box(
    pos=vector(0.45, CARPET_TOP - 0.01, 0),
    size=vector(1.4, 0.02, 0.55),
    color=vector(0.42, 0.25, 0.12)
)

np.random.seed(1)

for i in range(500):
    xr = np.random.uniform(-0.15, 1.05)
    zr = np.random.uniform(-0.25, 0.25)

    curve(
        pos=[
            vector(xr, CARPET_TOP, zr),
            vector(
                xr + np.random.uniform(-0.004, 0.004),
                CARPET_TOP + np.random.uniform(0.002, 0.012),
                zr + np.random.uniform(-0.004, 0.004)
            )
        ],
        radius=0.00045,
        color=vector(0.08, 0.50, 0.08)
    )

START_X = -0.05
START_Z = 0.0
START_Y = CARPET_TOP + R

ball = sphere(
    pos=vector(START_X, START_Y, START_Z),
    radius=R,
    color=color.gray(0.85),
    make_trail=False
)

straight_line = curve(
    pos=[
        vector(START_X, START_Y + 0.004, 0),
        vector(0.85, START_Y + 0.004, 0)
    ],
    radius=0.0015,
    color=color.white
)

straight_label = label(
    pos=vector(0.82, START_Y + 0.035, 0),
    text='straight path\nwithout drift',
    height=11,
    box=False,
    color=color.white
)

path_curve = curve(
    radius=0.004,
    color=color.cyan
)

path_curve.append(pos=ball.pos)

marker_offsets = []
marker_colors = []
marker_sizes = []
marker_offsets.append(vector(R, 0, 0))
marker_colors.append(color.white)
marker_sizes.append(0.007)
marker_offsets.append(vector(-R, 0, 0))
marker_colors.append(color.red)
marker_sizes.append(0.006)
for angle_i in np.linspace(0, 2 * np.pi, 14, endpoint=False):
    marker_offsets.append(
        vector(
            R * np.cos(angle_i),
            R * np.sin(angle_i),
            0
        )
    )
    marker_colors.append(color.yellow)
    marker_sizes.append(0.0038)

for angle_i in np.linspace(0, 2 * np.pi, 6, endpoint=False):
    marker_offsets.append(
        vector(
            R * np.cos(angle_i),
            0,
            R * np.sin(angle_i)
        )
    )
    marker_colors.append(color.cyan)
    marker_sizes.append(0.0025)

markers = []

for i, offset in enumerate(marker_offsets):
    markers.append(
        sphere(
            pos=ball.pos + offset,
            radius=marker_sizes[i],
            color=marker_colors[i]
        )
    )

def update_markers():
    for i in range(len(markers)):
        markers[i].pos = ball.pos + marker_offsets[i]

def apply_ball_rotation(angle, axis):
    global marker_offsets

    if mag(axis) == 0:
        return

    axis = norm(axis)

    ball.rotate(
        angle=angle,
        axis=axis,
        origin=ball.pos
    )

    for i in range(len(marker_offsets)):
        marker_offsets[i] = marker_offsets[i].rotate(
            angle=angle,
            axis=axis
        )

    update_markers()
spin_arrow = arrow(
    pos=ball.pos,
    axis=vector(0, 0.06 * SPIN_DIR, 0),
    shaftwidth=0.0035,
    color=color.red
)

velocity_arrow = arrow(
    pos=ball.pos,
    axis=vector(0.10, 0, 0),
    shaftwidth=0.0035,
    color=color.yellow
)

drift_arrow = arrow(
    pos=ball.pos,
    axis=vector(0, 0, 0.06),
    shaftwidth=0.0035,
    color=color.cyan
)
info = label(
    pos=vector(0.93, 0.23, -0.22),
    text='',
    height=13,
    box=True,
    opacity=0.55,
    color=color.white,
    background=color.black
)

x = START_X
z = START_Z
y = START_Y

v = INITIAL_SPEED
theta = 0.0
omega_z = 2 * np.pi * SPIN_FREQ * SPIN_DIR
a_roll = Ds * g / (R * (1 + K))
a_drift = (D**2 * FRICTION * g) / (2 * R**2 * (1 + K))
omega_dot = (FRICTION * g * D) / (K * R**2)
t = 0.0
step = 0
start_x = x
start_z = z
while True:
    rate(80)

    if v <= 0.03:
        v = 0
        omega_z = 0
        velocity_arrow.axis = vector(0, 0, 0)
        drift_arrow.axis = vector(0, 0, 0)
        spin_arrow.axis = vector(0, 0, 0)
        break

    if x >= 1.05:
        break

    old_pos = vector(x, y, z)

    if omega_z > 0:
        spin_sign = 1
    elif omega_z < 0:
        spin_sign = -1
    else:
        spin_sign = 0

    if spin_sign != 0:
        theta += spin_sign * (a_drift / max(v, 0.05)) * dt

    v -= a_roll * dt

    if v < 0:
        v = 0

    vx = v * np.cos(theta)
    vz = v * np.sin(theta)

    x += vx * dt
    z += vz * dt

    new_pos = vector(x, y, z)

    ds = mag(new_pos - old_pos)

    ball.pos = new_pos
    update_markers()

    if step % 4 == 0:
        path_curve.append(pos=ball.pos)

    move_dir = vector(vx, 0, vz)

    if mag(move_dir) > 0:
        move_dir = norm(move_dir)

        roll_axis = cross(vector(0, 1, 0), move_dir)
        roll_angle = ds / R

        apply_ball_rotation(
            angle=roll_angle,
            axis=roll_axis
        )

        if omega_z != 0:
            apply_ball_rotation(
                angle=omega_z * dt,
                axis=vector(0, 1, 0)
            )

        velocity_arrow.pos = ball.pos
        velocity_arrow.axis = move_dir * 0.10

        if spin_sign != 0:
            drift_dir = vector(-np.sin(theta), 0, np.cos(theta)) * spin_sign
            drift_arrow.pos = ball.pos
            drift_arrow.axis = norm(drift_dir) * 0.06
        else:
            drift_arrow.pos = ball.pos
            drift_arrow.axis = vector(0, 0, 0)

    if spin_sign != 0:
        omega_z -= spin_sign * omega_dot * dt

        if omega_z * spin_sign < 0:
            omega_z = 0

    spin_arrow.pos = ball.pos

    if omega_z != 0:
        spin_arrow.axis = vector(0, 0.06 * np.sign(omega_z), 0)
    else:
        spin_arrow.axis = vector(0, 0, 0)

    forward_distance = x - start_x
    lateral_drift = abs(z - start_z)
    drift_ratio = lateral_drift / max(forward_distance, 0.001)

    rolling_omega = v / R

    info.text = (
        "Correct rolling simulation\n"
        f"Time: {t:.2f} s\n"
        f"Velocity: {v:.2f} m/s\n"
        f"Rolling angular speed: {rolling_omega:.1f} rad/s\n"
        f"Vertical spin speed: {omega_z:.1f} rad/s\n"
        f"Forward distance: {forward_distance:.3f} m\n"
        f"Lateral drift: {lateral_drift:.3f} m\n"
        f"Drift / Forward: {drift_ratio:.3f}\n"
        f"Drift angle: {np.degrees(theta):.1f} deg\n"
        f"Rolling deceleration: {a_roll:.3f} m/s^2\n"
        f"Drift acceleration: {a_drift:.3f} m/s^2"
    )

    t += dt
    step += 1

info.text += "\n\nSimulation finished."

print("Simulation finished.")
print(f"Total time: {t:.2f} s")
print(f"Forward distance: {x - start_x:.3f} m")
print(f"Lateral drift: {abs(z - start_z):.3f} m")
print(f"Drift ratio: {abs(z - start_z) / max(x - start_x, 0.001):.3f}")
print(f"Final rolling angular speed: {v / R:.1f} rad/s")
print(f"Final vertical spin speed: {omega_z:.1f} rad/s")
