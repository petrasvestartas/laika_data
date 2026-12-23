import cadquery as cq
from math import radians, cos, sin

# Base plate dimensions (max 100)
base_width = 80.0
base_depth = 50.0
base_thickness = 8.0
base_fillet = 2.0

# Clip geometry
clip_beam_width = 6.0
clip_thickness = 4.0
clip_sweep_length = 20.0

# Pocket cavity in base
pocket_width = 40.0
pocket_depth = 30.0
pocket_cut_depth = 5.0
pocket_fillet = 1.5

# Mounting holes
mount_hole_dia = 6.0
mount_hole_spacing = 30.0
mount_hole_offset_y = 12.0

# Create base plate
base = (
    cq.Workplane('XY')
    .rect(base_width, base_depth)
    .extrude(base_thickness)
    .edges('|Z')
    .tag('base_edges')
    .end()
)

# Pocket cavity cut on top surface
pocket = (
    cq.Workplane('XY')
    .workplane(offset=base_thickness)
    .rect(pocket_width, pocket_depth)
    .extrude(-pocket_cut_depth)
    .edges('|Z')
    .fillet(pocket_fillet)
)

base = base.cut(pocket)

# Sweep path for clip (quarter‑circle arc)
path_radius = clip_sweep_length / 2.0
arc_center_x = -base_width/2 + path_radius
arc_center_y = -base_depth/2

sweep_path = (
    cq.Workplane('XY')
    .moveTo(arc_center_x - path_radius, arc_center_y)
    .threePointArc(
        (arc_center_x, arc_center_y + path_radius),
        (arc_center_x + path_radius, arc_center_y)
    )
    .wire()
)

# Clip cross‑section profile (simple rectangle)
clip_profile = (
    cq.Workplane('XY')
    .moveTo(-clip_beam_width/2, 0)
    .lineTo(-clip_beam_width/2, clip_thickness)
    .lineTo(clip_beam_width/2, clip_thickness)
    .lineTo(clip_beam_width/2, 0)
    .close()
)

# Position profile, sweep, lift to base height
clip_body = (
    clip_profile
    .translate((arc_center_x - path_radius, arc_center_y, 0))
    .sweep(sweep_path, transition='round')
    .translate((0, 0, base_thickness))
)

# Union clip with base
assembly = base.union(clip_body)

# Mounting holes on top surface
assembly = (
    assembly
    .workplane(offset=base_thickness)
    .pushPoints([(-mount_hole_spacing/2, mount_hole_offset_y), (mount_hole_spacing/2, mount_hole_offset_y)])
    .hole(mount_hole_dia)
)

# Fillet base outer edges
assembly = assembly.edges(tag='base_edges').fillet(base_fillet)

result = assembly
