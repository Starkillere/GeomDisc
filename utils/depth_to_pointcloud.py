import numpy as np
import open3d as o3d

def depth_to_pointcloud(rgb, depth, scale=1.0, focal=None):
    """Construit un nuage de points coloré depuis une depth map"""
    h, w = depth.shape
    if focal is None:
        focal = 0.8 * max(h, w)

    cx, cy = w / 2.0, h / 2.0
    ys, xs = np.meshgrid(np.arange(h), np.arange(w), indexing='ij')
    z = depth * scale + 1e-6
    x = (xs - cx) * z / focal
    y = (ys - cy) * z / focal

    pts = np.stack((x, y, z), axis=-1).reshape(-1, 3)
    colors = (rgb.reshape(-1, 3) / 255.0).astype(np.float64)

    mask = z.reshape(-1) < (np.percentile(z, 98))
    pts, colors = pts[mask], colors[mask]

    pcd = o3d.geometry.PointCloud()
    pcd.points = o3d.utility.Vector3dVector(pts)
    pcd.colors = o3d.utility.Vector3dVector(colors)
    return pcd

def clean_pcd(pcd, voxel_size=0.005):
    """Nettoyage du nuage de points"""
    pcd_down = pcd.voxel_down_sample(voxel_size)
    pcd_down, _ = pcd_down.remove_statistical_outlier(nb_neighbors=20, std_ratio=2.0)
    return pcd_down
