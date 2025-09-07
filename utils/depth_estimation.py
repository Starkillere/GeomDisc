import torch
import cv2
import numpy as np

def estimate_depth(image_path, model_type="DPT_Large"):
    """Retourne (image RGB, carte de profondeur normalisée [0,1])"""
    img = cv2.cvtColor(cv2.imread(image_path), cv2.COLOR_BGR2RGB)

    model = torch.hub.load("intel-isl/MiDaS", model_type)
    model.eval()
    transforms = torch.hub.load("intel-isl/MiDaS", "transforms")
    transform = transforms.dpt_transform if "DPT" in model_type else transforms.small_transform

    input_batch = transform(img).unsqueeze(0)

    with torch.no_grad():
        prediction = model(input_batch)
        prediction = torch.nn.functional.interpolate(
            prediction.unsqueeze(1),
            size=img.shape[:2],
            mode="bicubic",
            align_corners=False,
        ).squeeze()

    depth = prediction.cpu().numpy()
    depth = (depth - depth.min()) / (depth.max() - depth.min())
    return img, depth
