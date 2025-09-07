import os
import numpy as np
import open3d as o3d

from utils.depth_estimation import estimate_depth
from utils.depth_to_pointcloud import depth_to_pointcloud, clean_pcd
from utils.mesh_reconstruction import poisson_mesh, simplify_mesh
from utils.analysis import discrete_gaussian_curvature
from utils.visualization import show_depth, view_geometry

DATA_DIR = "data"
OUTPUT_DIR = "outputs"

def main():
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    img_path = os.path.join(DATA_DIR, "Oumaima.png")

    # 1. Estimation profondeur
    rgb, depth = estimate_depth(img_path)
    show_depth(depth, save_path=os.path.join(OUTPUT_DIR, "depth.png"))

    # 2. Point cloud
    pcd = depth_to_pointcloud(rgb, depth)
    pcd = clean_pcd(pcd)
    o3d.io.write_point_cloud(os.path.join(OUTPUT_DIR, "pointcloud.ply"), pcd)

    # 3. Reconstruction mesh
    mesh = poisson_mesh(pcd, depth=9)
    o3d.io.write_triangle_mesh(os.path.join(OUTPUT_DIR, "mesh_raw.ply"), mesh)


    mesh_simpl = simplify_mesh(mesh, target_triangles=5000)
    o3d.io.write_triangle_mesh(os.path.join(OUTPUT_DIR, "mesh_simplified.ply"), mesh_simpl)

    K = discrete_gaussian_curvature(mesh_simpl)
    np.save(os.path.join(OUTPUT_DIR, "curvature.npy"), K)

    view_geometry(mesh_simpl)

if __name__ == "__main__":
    main()
