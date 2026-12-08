import numpy as np

class CelestialBody:

    def __init__(self, name, mass, position, momentum):

        self.name = name
        self.mass = mass
        self.position = np.array(position, dtype=float)
        self.momentum = np.array(momentum, dtype=float)
        self.velocity = np.zeros(3)
        self.distance = 0
        self.forces = 0

    def display_information(self):

        print('Name:',self.name)
        print('Mass:',self.mass)
        print('Position:',self.position)
        print('Momentum:',self.momentum)


    def calculate_velocity(self):

        self.velocity = self.momentum/self.mass
        return self.velocity

    def display_velocity(self):

        self.calculate_velocity()
        print('Velocity:',self.velocity)

    def calculate_distance(self, other):

        self.distance = np.linalg.norm(self.position - other.position)
        return self.distance
    
    def display_distance(self, other):

        self.calculate_distance(other)
        print('Distance:',self.distance)

    def calculate_gravitational_forces(self, other):

        G = 6.67430*10**(-11)
        self.forces = G*( self.mass * other.mass )/(self.distance ** 2)
        return self.forces

    def display_forces(self, other):
    
            self.calculate_gravitational_forces(other)
            print(f'Gravitational forces between {self.name} and {other.name}:',self.forces)
    
    
earth = CelestialBody(
    "Earth",
    5.972e24,
    [150e9, 0, 0],
    [0, 1.78e29, 0]
)

mars = CelestialBody(
    "Mars",
    6.417e23,
    [228e9, 0, 0],
    [0, 1.52e29, 0]
)



earth.display_velocity()
earth.display_distance(mars)
earth.display_forces(mars)