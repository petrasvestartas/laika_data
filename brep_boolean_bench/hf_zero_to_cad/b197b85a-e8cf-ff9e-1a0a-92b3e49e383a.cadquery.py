import cadquery as cq

# Dimensions
housing_length = 80.0
housing_width = 40.0
housing_height = 20.0
wall_thickness = 3.0
groove_width = 10.0
groove_depth = 6.0
chamfer_size = 1.5
fillet_radius = 2.0
mount_hole_dia = 4.0
mount_hole_spacing = 20.0
mount_hole_count = 2

# Helper to get the current solid for edge operations
def firstSolid(self):
    return self.newObject([self.findSolid()])

cq.Workplane.firstSolid = firstSolid

# Base housing external block
result = (
    cq.Workplane("XY")
    .rect(housing_length, housing_width)
    .extrude(housing_height)
    # Create internal cavity
    .faces(">Z")
    .workplane()
    .rect(housing_length - 2 * wall_thickness, housing_width - 2 * wall_thickness)
    .cutBlind(-(housing_height - wall_thickness))
    # Tag interior face workplane for further features
    .faces("<Z")
    .workplane()
    .tag("interior_top")
    # Linear bearing groove cut into the interior floor
    .workplaneFromTagged("interior_top")
    .center(0, 0)
    .rect(housing_length - 2 * wall_thickness, groove_width)
    .cutBlind(-groove_depth)
    # Chamfer entrance on front face
    .faces(">X")
    .edges()
    .chamfer(chamfer_size)
    # Fillet internal vertical edges for strength
    .firstSolid()
    .edges("|Z")
    .fillet(fillet_radius)
    # Mounting holes on right side
    .faces(">Y")
    .workplane()
    .rarray(mount_hole_spacing, 0, mount_hole_count, 1)
    .hole(mount_hole_dia)
)
