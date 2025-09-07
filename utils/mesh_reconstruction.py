import numpy as np
import open3d as o3d

def poisson_mesh(pcd, depth=9):
    """Reconstruction de surface par Poisson"""
    pcd.estimate_normals(search_param=o3d.geometry.KDTreeSearchParamHybrid(radius=0.01, max_nn=30))
    pcd.orient_normals_consistent_tangent_plane(30)

    mesh, densities = o3d.geometry.TriangleMesh.create_from_point_cloud_poisson(pcd, depth=depth)
    densities = np.asarray(densities)
    density_cutoff = np.quantile(densities, 0.01)

    triangles_to_keep = [
        tri for tri in np.asarray(mesh.triangles)
        if all(densities[v] > density_cutoff for v in tri)
    ]

    mesh_clean = o3d.geometry.TriangleMesh()
    mesh_clean.vertices = mesh.vertices
    mesh_clean.triangles = o3d.utility.Vector3iVector(np.array(triangles_to_keep))
    mesh_clean.remove_unreferenced_vertices()
    mesh_clean.compute_vertex_normals()
    return mesh_clean

def simplify_mesh(mesh, target_triangles=5000):
    """Simplification de maillage avec conservation générale des plis"""
    simplified = mesh.simplify_quadric_decimation(target_number_of_triangles=target_triangles)
    simplified.remove_degenerate_triangles()
    simplified.remove_unreferenced_vertices()
    simplified.compute_vertex_normals()
    return simplified
