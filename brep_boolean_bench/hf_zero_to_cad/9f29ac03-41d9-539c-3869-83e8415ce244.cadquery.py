import cadquery as cq
import math

# Gear parameters
module = 2.6
num_teeth = 20
pressure_angle_deg = 20.0
gear_thickness = 10.0

# Derived dimensions
pitch_diameter = module * num_teeth
pitch_radius = pitch_diameter / 2.0
addendum = module
Dedendum = 1.25 * module
outer_diameter = pitch_diameter + 2 * addendum
outer_radius = outer_diameter / 2.0
root_diameter = pitch_diameter - 2 * Dedendum
root_radius = root_diameter / 2.0
base_radius = pitch_radius * math.cos(math.radians(pressure_angle_deg))

# Tooth geometry
circular_pitch = math.pi * module
half_tooth_angle = (circular_pitch / 2.0) / pitch_radius  # radians

# Involute points from base to outer radius
num_inv_pts = 15
inv_pts = []
for i in range(num_inv_pts + 1):
    r = base_radius + (outer_radius - base_radius) * i / num_inv_pts
    phi = math.sqrt(r * r - base_radius * base_radius) / base_radius
    x = base_radius * (math.cos(phi) + phi * math.sin(phi))
    y = base_radius * (math.sin(phi) - phi * math.cos(phi))
    inv_pts.append((x, y))

# Build tooth profile (2D)
right_root = (root_radius * math.cos(-half_tooth_angle), root_radius * math.sin(-half_tooth_angle))
left_root = (root_radius * math.cos(half_tooth_angle), root_radius * math.sin(half_tooth_angle))
right_inv = []
left_inv = []
for x, y in inv_pts:
    r = math.hypot(x, y)
    base_ang = math.atan2(y, x)
    # right side
    ang_r = base_ang - half_tooth_angle
    xr = r * math.cos(ang_r)
    yr = r * math.sin(ang_r)
    right_inv.append((xr, yr))
    # left side
    ang_l = base_ang + half_tooth_angle
    xl = r * math.cos(ang_l)
    yl = r * math.sin(ang_l)
    left_inv.append((xl, yl))

pts = []
pts.append(right_root)
pts.extend(right_inv)
pts.append(left_inv[-1])
pts.extend(reversed(left_inv[:-1]))
pts.append(left_root)

# Base cylinder (root)
gear = (
    cq.Workplane('XY')
    .circle(root_radius)
    .extrude(gear_thickness)
)

# Tooth solid
tooth = (
    cq.Workplane('XY')
    .polyline(pts)
    .close()
    .extrude(gear_thickness)
)

# Add teeth via polar array (union)
for i in range(num_teeth):
    angle = i * 360.0 / num_teeth
    gear = gear.union(tooth.rotate((0, 0, 0), (0, 0, 1), angle))

# Ventilation slots (radial rectangular slots)
slot_width = 2.0
slot_len = outer_radius - root_radius - 2.0
num_slots = 8
slot_body = (
    cq.Workplane('XY')
    .rect(slot_width, slot_len)
    .extrude(gear_thickness + 2)
    .translate((0, root_radius + slot_len / 2.0, 0))
)
for i in range(num_slots):
    angle = i * 360.0 / num_slots
    gear = gear.cut(slot_body.rotate((0, 0, 0), (0, 0, 1), angle))

# Balance holes (simple through holes)
hole_dia = 3.0
hole_radius = hole_dia / 2.0
num_holes = 6
hole_offset = root_radius - 4.0
hole_body = (
    cq.Workplane('XY')
    .circle(hole_radius)
    .extrude(gear_thickness + 1)
    .translate((hole_offset, 0, 0))
)
for i in range(num_holes):
    angle = i * 360.0 / num_holes
    gear = gear.cut(hole_body.rotate((0, 0, 0), (0, 0, 1), angle))

# Chamfer outer cylindrical edge (vertical edges)
chamfer_dist = 0.5
result = gear.edges("|Z").chamfer(chamfer_dist)
