import cv2
import matplotlib.pyplot as plt
import open3d as o3d

def show_depth(depth, save_path=None):
    """Affiche et sauvegarde une depth map"""
    depth_img = (depth * 255).astype("uint8")
    cv2.imshow("Depth Map", depth_img)
    cv2.waitKey(0)
    cv2.destroyAllWindows()
    if save_path:
        cv2.imwrite(save_path, depth_img)

def view_geometry(geom):
    """Affichage interactif avec Open3D"""
    o3d.visualization.draw_geometries([geom])