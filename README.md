# Spinning Ball Drift Motion Simulation

## 1. Project Overview

This project is a VPython simulation of the drift motion of a spinning golf ball on a soft surface such as carpet or a blanket.

When a ball rolls on a flat surface, it is natural to expect that it will move in a straight line. However, when the ball is also spinning about a nearly vertical axis, the path can gradually curve sideways. This curved motion is called drift motion.

The simulation shows the combined motion of:

* forward translational motion,
* rolling rotation,
* vertical-axis spin,
* and lateral drift.

This project was created by **Group 2 (Ctrl Z)** in **General Physics I, BS103A-04**.

---

## 2. Project Purpose

The purpose of this project is to visually explain the physical model discussed in the mechanics paper study.

This simulation helps demonstrate that the ball is not simply sliding. Instead, it rolls forward according to the rolling condition while also spinning about the vertical axis. The vertical spin produces a small change in the direction of motion, which results in a curved trajectory.

---

## 3. Physics Background

The simulation is based on the model of a spinning ball rolling on a deformable surface.

Because the carpet or blanket is soft, the contact between the ball and the surface is not an ideal single point. The normal force and kinetic friction force can effectively act slightly ahead of the center of mass.

The forward-shifted normal force produces rolling resistance and slows the ball down. The forward-shifted kinetic friction force changes the direction of the ball’s motion and causes the lateral drift.

The rolling condition is:

```math
\omega_{\text{roll}} = \frac{v}{R}
```

The speed decreases due to rolling resistance:

```math
\frac{dv}{dt} = -\frac{D_s g}{R(1+K)}
```

The turning motion is modeled by:

```math
v\frac{d\theta}{dt}
=
\frac{D^2 \mu_k g}{2R^2(1+K)}
```

---

## 4. Development Environment

| Item               | Description              |
| ------------------ | ------------------------ |
| Language           | Python                   |
| Main Library       | VPython                  |
| Additional Library | NumPy                    |
| Main File          | `spinning_ball_drift.py` |
| Simulation Type    | 3D physics simulation    |
| Course             | General Physics I        |
| Section            | BS103A-04                |
| Group              | Group 2 (Ctrl Z)         |

---

## 5. Installation

Install Python first.

For Windows:

```bash
py -m pip install "setuptools<81"
py -m pip install vpython numpy
```

For macOS or Linux:

```bash
python3 -m pip install "setuptools<81"
python3 -m pip install vpython numpy
```

---

## 6. How to Run

Download the repository and open a terminal in the project folder.

For Windows:

```bash
py spinning_ball_drift.py
```

For macOS or Linux:

```bash
python3 spinning_ball_drift.py
```

After running the file, a VPython 3D simulation window will open.

---

## 7. Main Features

This simulation includes:

* 3D animation of a golf ball on a soft surface,
* forward rolling motion,
* vertical-axis spin,
* lateral drift trajectory,
* straight reference path without drift,
* real-time display of velocity, distance, drift, and angular speeds,
* visual markers on the ball to make rolling rotation easier to observe,
* vertical spin that decreases before the forward rolling motion stops.

---

## 8. Main Parameters

| Variable        | Meaning                                 | Value       |
| --------------- | --------------------------------------- | ----------- |
| `INITIAL_SPEED` | Initial speed of the ball               | `0.94 m/s`  |
| `FRICTION`      | Coefficient of kinetic friction         | `0.27`      |
| `SPIN_FREQ`     | Initial vertical spin frequency         | `20 Hz`     |
| `m`             | Mass of golf ball                       | `0.046 kg`  |
| `R`             | Radius of golf ball                     | `0.0214 m`  |
| `K`             | Moment of inertia constant              | `0.383`     |
| `D`             | Forward shift of kinetic friction force | `0.0077 m`  |
| `Ds`            | Forward shift of normal force           | `0.00184 m` |

---

## 9. Project Structure

```text
spinning-ball-drift/
│
├── README.md
└── spinning_ball_drift.py
```

---

## 10. Simulation Details

The ball starts directly on the carpet or blanket with an initial velocity. There is no ramp in this version.

The forward rolling rotation is calculated from the actual distance traveled by the ball:

```python
roll_angle = ds / R
```

This means that the ball rotates only as much as it actually moves forward. Therefore, the ball is not simply sliding.

The vertical-axis spin decreases with time. In the final version, the vertical spin stops before the forward rolling motion stops. After that, the ball continues to roll forward until its translational speed becomes almost zero.

---

## 11. Reference

This project is based on the following paper:

K. Zengel and C. Tamer, “The drift motion of a spinning ball on carpet,” *American Journal of Physics* 91, 28–33 (2023).

It is also based on our General Physics I group project report:

*An Explanatory Guide and Step-by-Step Analysis of “The Drift Motion of a Spinning Ball on Carpet”*

---

## 12. Authors

Created by **Group 2 (Ctrl Z)**
General Physics I, **BS103A-04**
DGIST
