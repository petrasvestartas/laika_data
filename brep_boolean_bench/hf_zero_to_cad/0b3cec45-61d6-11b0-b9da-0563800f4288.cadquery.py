import cadquery as cq

# Parameters
clip_width = 80.0            # total width of clip (X direction)
clip_thickness = 4.0         # extrusion thickness (Z direction)
clip_height = 30.0           # overall height of the clip profile (Y direction)
lip_height = 8.0             # height of the grip lip at the top
lip_radius = 2.0             # fillet radius for the lip transition
outer_fillet = 3.0           # fillet radius on outer perimeter edges

rib_margin = 5.0             # margin from outer edges to start rib area
rib_width = 2.0              # width of each rib
rib_depth = 3.0              # depth of rib cut (into the top surface)
rib_height = 1.5             # height of rib cut (negative Z direction)
rib_spacing = 3.0            # spacing between ribs

# Derived dimensions
rib_area_width = clip_width - 2 * rib_margin
rib_area_depth = clip_height - lip_height - rib_margin
rib_pitch = rib_width + rib_spacing
rib_columns = int((rib_area_width + rib_spacing) // rib_pitch)
if rib_columns < 1:
    rib_columns = 1
rib_rows = int((rib_area_depth + rib_spacing) // rib_pitch)
if rib_rows < 1:
    rib_rows = 1


def clip_profile(width, height, lip_h, lip_r):
    half_w = width / 2.0
    return (
        cq.Workplane("XY")
        .moveTo(-half_w, 0)
        .lineTo(half_w, 0)
        .lineTo(half_w, height - lip_h - lip_r)
        .threePointArc((half_w - lip_r, height - lip_h), (half_w - lip_r, height - lip_h + lip_r))
        .lineTo(-half_w + lip_r, height - lip_h + lip_r)
        .threePointArc((-half_w, height - lip_h), (-half_w, height - lip_h - lip_r))
        .lineTo(-half_w, 0)
        .close()
    )

# Base solid
base = (
    clip_profile(clip_width, clip_height, lip_height, lip_radius)
    .extrude(clip_thickness)
)

# Apply fillet to outer perimeter edges before adding ribs
filleted = (
    base
    .edges("|Z")
    .fillet(outer_fillet)
)

# Add ribbed seat on the top surface (lip area)
result = (
    filleted
    .faces('>Z')
    .workplane()
    .center(0, (clip_height - lip_height) / 2.0 - rib_margin)
    .rect(rib_area_width, rib_area_depth)
    .rarray(
        xSpacing=rib_pitch,
        ySpacing=rib_pitch,
        xCount=rib_columns,
        yCount=rib_rows,
        center=True,
    )
    .cutBlind(-rib_height)
)
