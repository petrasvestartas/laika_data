import cadquery as cq

# Parameters (scaled within 0-100 unit range)
outer_radius = 30.0          # Maximum outer radius of knob
inner_radius = 8.0           # Shaft radius at bottom
height = 40.0                # Total height of knob
taper_start = 5.0            # Height where taper begins from shaft
rib_thick = 2.0              # Thickness of peripheral rib
rib_height = 8.0             # Axial height of rib
marker_depth = 4.0           # Radial depth of recessed marker pocket
marker_width = 6.0           # Axial width of marker pocket
marker_angle = 20.0          # Angular offset from vertical for marker centerline
chamfer = 1.0                # Chamfer size on lower face edges

# 1. Tapered profile on XZ plane, then revolve around Z axis
profile = (
    cq.Workplane("XZ")
    .moveTo(0, 0)                       # Axis origin
    .lineTo(inner_radius, taper_start)  # Vertical shaft segment
    .lineTo(outer_radius, height)      # Tapered outer edge
    .close()                             # Close back to axis
)
knob_body = profile.revolve()

# 2. Compute radius of knob at the mid‑height of the rib (linear interpolation)
mid_z = taper_start + (height - taper_start) / 2.0
radius_at_mid = inner_radius + (outer_radius - inner_radius) * ((mid_z - taper_start) / (height - taper_start))

# 3. Peripheral rib as a thin annular protrusion intersecting the body
rib = (
    cq.Workplane("XY")
    .workplane(offset=mid_z)
    .circle(radius_at_mid + rib_thick)
    .circle(radius_at_mid)
    .extrude(rib_height)
)

# 4. Recessed marker pocket on the side (rectangular cut)
# Position the pocket so its center line is rotated about Z by marker_angle
marker = (
    cq.Workplane("XZ")
    .center(outer_radius - marker_depth / 2.0, height / 2.0)
    .rect(marker_width, marker_depth)
    .rotate((0, 0, 0), (0, 0, 1), marker_angle)
    .extrude(-marker_depth)
)

# 5. Assemble: add rib and cut marker from the main body
result = knob_body.union(rib).cut(marker)

# 6. Chamfer lower face edges for safety
result = (
    result
    .faces("<Z")
    .edges()
    .chamfer(chamfer)
)
