import numpy as np
import trimesh

def _gen_mesh(limit_x: tuple[int, int], limit_y: tuple[int, int], limit_z: tuple[int, int], resolution: int):
    x = np.linspace(limit_x[0], limit_x[1], resolution)
    y = np.linspace(limit_y[0], limit_y[1], resolution)
    x, y = np.meshgrid(x, y)

    z = _mesh_func(x, y)

    vertices = np.column_stack((x.flatten(), z.flatten(), y.flatten()))

    faces = []
    rows, cols = x.shape

    for i in range(rows - 1):
        for j in range(cols - 1):
            idx = i * cols + j
            faces.append([idx, idx + 1, idx + cols])
            faces.append([idx + 1, idx + cols + 1, idx + cols])

    faces = np.array(faces)

    mesh = trimesh.Trimesh(vertices=vertices, faces=faces)
    mesh = mesh.slice_plane([0, limit_z[0], 0], [0, 1, 0])
    mesh = mesh.slice_plane([0, limit_z[1], 0], [0, -1, 0])
    mesh.export('mesh.obj')

def _mesh_func(x, y):
    return ((x ** 2) - 1) * ((y ** 2) - 1)

_gen_mesh((-3, 3), (-3, 3), (-3, 3), resolution=32)
