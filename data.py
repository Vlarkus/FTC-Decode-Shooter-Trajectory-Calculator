from dataclasses import dataclass

@dataclass
class Point3D:
    x: float
    y: float
    z: float

def default_points():
    shooter = Point3D(1.85, 0.5, 0.25)
    target = Point3D(3.25, 3.33, 1.067)
    velocity = 10.0
    min_velocity = 10.0
    return {"shooter": shooter, "target": target, "velocity": velocity, "min_velocity": min_velocity}
