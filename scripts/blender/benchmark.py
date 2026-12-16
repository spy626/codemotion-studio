"""Create the first deterministic CodeMotion Studio Blender benchmark."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

import bpy
from mathutils import Vector


def parse_args() -> argparse.Namespace:
    argv = sys.argv
    argv = argv[argv.index("--") + 1 :] if "--" in argv else []
    parser = argparse.ArgumentParser()
    parser.add_argument("--project", default="project.json")
    parser.add_argument("--output", default="renders/benchmark/frames")
    return parser.parse_args(argv)


def make_material(
    name: str,
    color: tuple[float, float, float, float],
    metallic: float = 0.0,
    roughness: float = 0.4,
):
    material = bpy.data.materials.new(name=name)
    material.diffuse_color = color
    material.use_nodes = True
    principled = material.node_tree.nodes.get("Principled BSDF")
    principled.inputs["Base Color"].default_value = color
    principled.inputs["Metallic"].default_value = metallic
    principled.inputs["Roughness"].default_value = roughness
    return material


def build_scene(project: dict, output_dir: Path) -> None:
    render = project["render"]
    width = int(render["width"])
    height = int(render["height"])
    fps = int(render["fps"])
    frame_count = int(render["duration_seconds"]) * fps

    bpy.ops.object.select_all(action="SELECT")
    bpy.ops.object.delete(use_global=False)

    scene = bpy.context.scene
    available_engines = bpy.types.RenderSettings.bl_rna.properties["engine"].enum_items.keys()
    scene.render.engine = (
        "BLENDER_EEVEE_NEXT"
        if "BLENDER_EEVEE_NEXT" in available_engines
        else "BLENDER_EEVEE"
    )
    scene.render.resolution_x = width
    scene.render.resolution_y = height
    scene.render.resolution_percentage = 100
    scene.render.fps = fps
    scene.frame_start = 1
    scene.frame_end = frame_count
    scene.render.image_settings.file_format = "PNG"
    scene.render.image_settings.color_mode = "RGBA"
    scene.render.image_settings.color_depth = "8"
    scene.render.film_transparent = False
    scene.render.filepath = str(output_dir / "frame_")
    scene.render.image_settings.compression = 15

    scene.world.color = (0.025, 0.035, 0.06)
    scene.view_settings.view_transform = "AgX"

    sphere_material = make_material(
        "Deep Ocean Blue", (0.035, 0.24, 0.62, 1.0), metallic=0.35, roughness=0.22
    )
    floor_material = make_material(
        "Matte Slate", (0.045, 0.06, 0.09, 1.0), roughness=0.82
    )

    bpy.ops.mesh.primitive_plane_add(size=200, location=(0, 0, -1))
    floor = bpy.context.object
    floor.name = "Ground"
    floor.data.materials.append(floor_material)

    bpy.ops.mesh.primitive_uv_sphere_add(
        segments=96, ring_count=48, radius=1, location=(-2.2, 0, 0)
    )
    sphere = bpy.context.object
    sphere.name = "Benchmark Sphere"
    sphere.data.materials.append(sphere_material)
    for polygon in sphere.data.polygons:
        polygon.use_smooth = True

    sphere.location = (-2.2, 0, 0)
    sphere.rotation_euler = (0, 0, 0)
    sphere.keyframe_insert(data_path="location", frame=1)
    sphere.keyframe_insert(data_path="rotation_euler", frame=1)
    sphere.location = (2.2, 0, 0)
    # The sphere travels 4.4 units with a radius of 1, so rotate around Y
    # by 4.4 radians to match the direction and distance of the roll.
    sphere.rotation_euler = (0, 4.4, 0)
    sphere.keyframe_insert(data_path="location", frame=frame_count)
    sphere.keyframe_insert(data_path="rotation_euler", frame=frame_count)

    if sphere.animation_data and sphere.animation_data.action:
        for fcurve in sphere.animation_data.action.fcurves:
            for keyframe in fcurve.keyframe_points:
                keyframe.interpolation = "LINEAR"

    bpy.ops.object.camera_add(location=(0, -10, 3.2))
    camera = bpy.context.object
    camera.name = "Main Camera"
    direction = Vector((0, 0, -0.1)) - camera.location
    camera.rotation_euler = direction.to_track_quat("-Z", "Y").to_euler()
    camera.data.lens = 48
    scene.camera = camera

    bpy.ops.object.light_add(type="AREA", location=(-3.5, -4.5, 6))
    key = bpy.context.object
    key.name = "Key Light"
    key.data.energy = 1250
    key.data.shape = "DISK"
    key.data.size = 5
    key.rotation_euler = (
        Vector((0, 0, 0)) - key.location
    ).to_track_quat("-Z", "Y").to_euler()

    bpy.ops.object.light_add(type="AREA", location=(4, 1.5, 3))
    rim = bpy.context.object
    rim.name = "Rim Light"
    rim.data.energy = 900
    rim.data.color = (0.2, 0.45, 1.0)
    rim.data.size = 4
    rim.rotation_euler = (
        Vector((0, 0, 0)) - rim.location
    ).to_track_quat("-Z", "Y").to_euler()

    scene.frame_set(1)


def main() -> None:
    args = parse_args()
    project_path = Path(args.project)
    output_dir = Path(args.output)
    project = json.loads(project_path.read_text(encoding="utf-8"))
    output_dir.mkdir(parents=True, exist_ok=True)
    build_scene(project, output_dir)
    bpy.ops.render.render(animation=True)


if __name__ == "__main__":
    main()
