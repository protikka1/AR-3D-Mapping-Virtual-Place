import math

def generate_inverted_sphere(filename, radius=10.0, rings=30, sectors=30):
    with open(filename, 'w') as f:
        f.write("# Inverted Sphere for AR Portal\n")

        # Vertices and UVs
        for r in range(rings + 1):
            v = r / float(rings)
            phi = v * math.pi
            for s in range(sectors + 1):
                u = s / float(sectors)
                theta = u * 2 * math.pi

                # Spherical coordinates
                x = radius * math.cos(theta) * math.sin(phi)
                y = radius * math.cos(phi)
                z = radius * math.sin(theta) * math.sin(phi)

                f.write(f"v {x} {y} {z}\n")

                # UVs (flip U for inside view if needed, but standard usually works if we flip faces)
                f.write(f"vt {1.0 - u} {v}\n")

                # Normals (point inward)
                nx = -math.cos(theta) * math.sin(phi)
                ny = -math.cos(phi)
                nz = -math.sin(theta) * math.sin(phi)
                f.write(f"vn {nx} {ny} {nz}\n")

        # Faces (inverted winding order)
        for r in range(rings):
            for s in range(sectors):
                first = (r * (sectors + 1)) + s + 1
                second = first + sectors + 1

                # Triangle 1 (inverted)
                f.write(f"f {first}/{first}/{first} {second}/{second}/{second} {first + 1}/{first + 1}/{first + 1}\n")
                # Triangle 2 (inverted)
                f.write(f"f {second}/{second}/{second} {second + 1}/{second + 1}/{second + 1} {first + 1}/{first + 1}/{first + 1}\n")

generate_inverted_sphere("app/src/main/assets/models/portal_sphere.obj")
