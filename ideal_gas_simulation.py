import numpy as np
import matplotlib.pyplot as plt
import matplotlib.animation as animation

class Particle:
    """A class representing a single particle in the simulation."""
    def __init__(self, x, y, vx, vy, radius=0.01, mass=1.0):
        """
        Initialize a particle with position, velocity, radius, and mass.
        """
        self.pos = np.array([x, y], dtype=float)
        self.vel = np.array([vx, vy], dtype=float)
        self.radius = radius
        self.mass = mass

    def move(self, dt):
        """Move the particle for a given time step dt."""
        self.pos += self.vel * dt

class SimulationBox:
    """A class to manage the simulation box and particles within it."""
    def __init__(self, num_particles=50, width=1.0, height=1.0, dt=0.01):
        """
        Initialize the simulation box.
        """
        self.num_particles = num_particles
        self.width = width
        self.height = height
        self.dt = dt
        self.particles = self._create_particles()

    def _create_particles(self):
        """Create a list of particles with random positions and velocities."""
        particles = []
        for _ in range(self.num_particles):
            # Random position within the box
            x = np.random.uniform(0, self.width)
            y = np.random.uniform(0, self.height)
            # Random velocity
            vx = np.random.uniform(-1, 1)
            vy = np.random.uniform(-1, 1)
            particles.append(Particle(x, y, vx, vy))
        return particles

    def update(self):
        """Update the state of the simulation for one time step."""
        for p in self.particles:
            p.move(self.dt)
            # Handle collisions with walls
            if p.pos[0] < 0 or p.pos[0] > self.width:
                p.vel[0] *= -1
            if p.pos[1] < 0 or p.pos[1] > self.height:
                p.vel[1] *= -1

def main():
    """Main function to run the simulation and animation."""
    sim_box = SimulationBox()

    # Set up the plot
    fig, ax = plt.subplots()
    ax.set_xlim(0, sim_box.width)
    ax.set_ylim(0, sim_box.height)
    ax.set_aspect('equal')

    # Create a scatter plot for the particles
    scatter = ax.scatter([p.pos[0] for p in sim_box.particles],
                           [p.pos[1] for p in sim_box.particles],
                           s=20)

    def animate(frame):
        """Animation function."""
        sim_box.update()
        # Update the positions of the scatter plot points
        positions = np.array([p.pos for p in sim_box.particles])
        scatter.set_offsets(positions)
        return scatter,

    # Create the animation
    ani = animation.FuncAnimation(fig, animate, frames=200, interval=50, blit=True)

    plt.show()

if __name__ == "__main__":
    main()
