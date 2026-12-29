# Physics Simulations

A collection of interactive physics simulations developed using Python and scientific computing libraries.

## Simulations

This repository currently includes four interactive simulations:

1. **Simple Harmonic Motion (SHM)** – Oscillatory particle motion.
2. **Simple Pendulum** – Multiple pendulums swinging under gravity.
3. **General Mechanics** – Particles, applied forces, gravity and wind.
4. **Physics Engine** – Particle dynamics and collision detection.

### Simple Harmonic Motion (SHM)

An interactive 2D simulation of particles undergoing simple harmonic motion.

**How to use:**

1. Run the simulation:
   ```bash
   python SHM_simulation.py
   ```

2. Click anywhere on the screen to set the particle's initial position (mean position).

3. Click a second location to set the particle's extreme position (initial displacement).

4. The particle will begin oscillating along the displacement direction.

5. Repeat the two-click process to add more oscillating particles.

6. Press **C** to clear all particles from the screen.

**Simulation parameters:**
- Angular frequency: 5 rad/s
- Window resolution: 1300 × 600
- Frame rate: 60 FPS
- Particle radius: 20 pixels

**Controls:**
| Input | Action |
|---|---|
| First mouse click | Set mean position |
| Second mouse click | Set extreme position |
| C | Clear all particles |
| Close window | Exit simulation |

### Simple Pendulum Simulation

An interactive 2D pendulum simulation built using Pygame. Users can create multiple pendulums and observe their motion under gravity.

**How to use:**

1. Run the simulation:
   ```bash
   python SIMPLE_PENDULUM.py
   ```

2. Click anywhere on the screen to create a pendulum bob at that position.

3. The pendulum automatically starts swinging from the selected position.

4. Click at different positions to create multiple pendulums with different initial displacements and lengths.

5. Press **C** to clear all pendulums.

**Simulation parameters:**
- Gravitational acceleration: 800 pixels/s²
- Ceiling pivot: Centre of the screen at (700, 100)
- Window resolution: 1400 × 700
- Frame rate: 60 FPS

**Controls:**

| Input | Action |
|---|---|
| Left mouse click | Create a pendulum |
| C | Clear all pendulums |
| Close window | Exit simulation |

**Visual elements:**
- Red horizontal line: Pendulum support.
- White line: Pendulum string.
- Green circle: Pendulum bob.

### General Mechanics Simulation

An interactive 2D physics sandbox built using Pygame. Create particles, apply external forces, and experiment with gravity, wind and particle motion.

**How to use:**

1. Run the simulation:
   ```bash
   python GENERAL_MECHANICS.py
   ```

2. Press **C** to create a particle at your current mouse position.

3. Press **G** to toggle gravity on or off.

4. Use the **Left** and **Right arrow keys** to decrease or increase horizontal wind force.

5. To apply force to a particle:
   - Click on the particle to select its starting position.
   - Click a second position to define the force direction and magnitude.
   - The particle receives the corresponding force.

6. Press **S** to pause or resume the simulation.

**Controls:**

| Input | Action |
|---|---|
| C | Create a particle |
| G | Toggle gravity |
| Left Arrow | Decrease wind |
| Right Arrow | Increase wind |
| S | Pause/resume simulation |
| First mouse click | Select a particle |
| Second mouse click | Apply force |
| Close window | Exit simulation |

**Visual elements:**
- Cyan circles: Particles.
- Red lines: Applied force vectors.

**Physics parameters:**
- Initial gravity: 0 pixels/s²
- Gravity when enabled: 800 pixels/s²
- Initial wind: 0
- Particle radius: 20 pixels
- Frame rate: 60 FPS
- Window resolution: 1300 × 600

The simulation includes particle motion, external forces, gravity, wind and boundary collision behaviour.

### Physics Engine

An interactive 2D physics simulation built using Pygame, featuring randomly generated particle velocities, gravity, and collision detection with user-created line segments.

**How to use:**

1. Run the simulation:
   ```bash
   python PHYSICS_ENGINE.py
   ```
2. Left-click to spawn a ball with random initial velocity.
3. Right-click once to select the starting point of a line.
4. Right-click again to complete the line.
5. Balls bounce when colliding with the lines.
6. Press **R** to remove the most recently created ball.
7. Press **C** to clear all balls and lines.

**Controls:**

| Input | Action |
|---|---|
| Left-click | Create ball |
| Right-click (twice) | Draw a line |
| R | Remove last ball |
| C | Clear everything |

**Physics features:**
- Random initial velocities
- Gravity
- Line-segment collision detection
- Velocity reflection during collisions
- Boundary collision handling

## Tech Stack

- Python
- NumPy
- Matplotlib
- Pygame
- Tkinter

## Getting Started

Clone the repository:

```bash
git clone https://github.com/anandstudio154/physics-simulations.git
cd physics-simulations
```

Install the required libraries:

```bash
pip install numpy matplotlib pygame
```

Run the desired simulation:

```bash
python filename.py
```

Replace `filename.py` with the relevant simulation file.

## Author

**Anand Kumar**

GitHub: [@anandstudio154](https://github.com/anandstudio154)
