import numpy as np
from PIL import Image
from Hitable import Scene, Sphere
from Material import Lambertian, Metal
from cli import render
from Camera import Camera
from Texture import *
from Light import *

# ---------------------------
# Textures
# ---------------------------
metallic_texture = ConstantTexture(np.array([0.9, 0.9, 0.9]))  # Robot metallic
blue_texture = ConstantTexture(np.array([0.2, 0.2, 0.5]))      # Optional accent
gray_texture = ConstantTexture(np.array([0.5, 0.5, 0.5]))      # Ground
diffuse_light_texture = ConstantTexture(np.array([4.0, 4.0, 4.0]))  # Light

# ---------------------------
# Materials
# ---------------------------
metal = Metal(metallic_texture)
blue = Lambertian(blue_texture)
gray = Lambertian(gray_texture)
light = DiffuseLight(diffuse_light_texture)

# ---------------------------
# Scene (Humanoid Robot)
# ---------------------------
scene = Scene([
    # Torso
    Sphere(np.array([0, 0, 0]), 0.5, metal),
    # Head
    Sphere(np.array([0, 0.7, 0]), 0.3, metal),
    # Left Arm
    Sphere(np.array([-0.7, 0.3, 0]), 0.15, metal),
    Sphere(np.array([-0.9, 0.3, 0]), 0.15, metal),
    # Right Arm
    Sphere(np.array([0.7, 0.3, 0]), 0.15, metal),
    Sphere(np.array([0.9, 0.3, 0]), 0.15, metal),
    # Left Leg
    Sphere(np.array([-0.2, -0.7, 0]), 0.2, metal),
    Sphere(np.array([-0.2, -1.1, 0]), 0.2, metal),
    # Right Leg
    Sphere(np.array([0.2, -0.7, 0]), 0.2, metal),
    Sphere(np.array([0.2, -1.1, 0]), 0.2, metal),
    # Ground
    Sphere(np.array([0, -2, 0]), 1.5, gray),
    # Light
    Sphere(np.array([1, 2, 3]), 0.1, light),
])

# ---------------------------
# Camera
# ---------------------------
camera = Camera(
    np.array([3, 1.2, 5]),   # Position
    target=np.array([0, 0, 0]),  # Look at
    vfov=24,
    aspect=16/9,
    aperture=0.0
)

# ---------------------------
# Render
# ---------------------------
render(camera, scene)