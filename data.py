from dataclasses import dataclass

@dataclass
class Point3D:
    x: float
    y: float
    z: float

def default_points():
    shooter = Point3D(0.0, 0.0, 0.0)
    target = Point3D(3.33, 3.5, 1.016)
    velocity = 10.0
    min_velocity = 10.0
    return {"shooter": shooter, "target": target, "velocity": velocity, "min_velocity": min_velocity}
