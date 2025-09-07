import numpy as np
import math

def discrete_gaussian_curvature(mesh):
    """Calcule la courbure discrète (angle déficit) aux sommets"""
    vertices = np.asarray(mesh.vertices)
    triangles = np.asarray(mesh.triangles)
    n = len(vertices)
    vert_angles_sum = np.zeros(n)

    def angle(u, v):
        cos = np.dot(u, v) / (np.linalg.norm(u) * np.linalg.norm(v) + 1e-12)
        cos = np.clip(cos, -1.0, 1.0)
        return math.acos(cos)

    for tri in triangles:
        a, b, c = vertices[tri[0]], vertices[tri[1]], vertices[tri[2]]
        ab, ac, bc = b - a, c - a, c - b
        ang_a = angle(ab, ac)
        ang_b = angle(-ab, bc)
        ang_c = angle(-ac, -bc)
        vert_angles_sum[tri[0]] += ang_a
        vert_angles_sum[tri[1]] += ang_b
        vert_angles_sum[tri[2]] += ang_c

    K = 2 * math.pi - vert_angles_sum
    return K
