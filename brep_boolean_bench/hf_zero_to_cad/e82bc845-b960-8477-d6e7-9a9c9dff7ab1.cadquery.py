import cadquery as cq

# Parameter definitions
leg_length_long = 80.0  # length of the longer leg
leg_length_short = 50.0  # length of the shorter leg (perpendicular)
leg_width = 20.0  # width of each leg
thickness = 5.0  # sheet metal thickness
chamfer_size = 1.0  # chamfer distance on outer edges
hole_diameter = 4.0
hole_rows = 2
hole_cols = 3
hole_spacing_x = 15.0
hole_spacing_y = 20.0
hole_offset_x = 10.0  # offset from inner corner along long leg
hole_offset_y = 10.0  # offset from inner corner along short leg

class LMountBracket:
    def __init__(self, workplane, measures):
        self.wp = workplane
        self.m = measures
        self.model = None
        self.build()

    def build(self):
        m = self.m
        # Create L-shaped profile using 2D sketch
        profile = (
            cq.Workplane("XY")
            .polyline([
                (0, 0),
                (m.leg_length_long, 0),
                (m.leg_length_long, m.leg_width),
                (m.leg_width, m.leg_width),
                (m.leg_width, m.leg_length_short + m.leg_width),
                (0, m.leg_length_short + m.leg_width),
                (0, 0),
            ])
            .close()
        )
        # Extrude to sheet thickness
        solid = profile.extrude(m.thickness)
        # Apply chamfer to all exterior edges (edges parallel to Z)
        solid = solid.edges("|Z").chamfer(m.chamfer_size)
        # Add through hole pattern of six on the long leg
        # Create a workplane on top face, offset to interior region where holes will be placed
        hole_wp = (
            solid.faces(">Z")
            .workplane(offset=0)
            .move(m.hole_offset_x, m.hole_offset_y)
        )
        # Create grid of hole positions using forConstruction rectangle
        hole_grid = (
            hole_wp.rect(
                (m.hole_cols - 1) * m.hole_spacing_x,
                (m.hole_rows - 1) * m.hole_spacing_y,
                forConstruction=True,
            )
            .vertices()
            .hole(m.hole_diameter)
        )
        # Combine holes with solid
        self.model = solid.union(hole_grid)

# Measures container
class Measures:
    def __init__(self, **kwargs):
        for k, v in kwargs.items():
            setattr(self, k, v)

measures = Measures(
    leg_length_long=leg_length_long,
    leg_length_short=leg_length_short,
    leg_width=leg_width,
    thickness=thickness,
    chamfer_size=chamfer_size,
    hole_diameter=hole_diameter,
    hole_rows=hole_rows,
    hole_cols=hole_cols,
    hole_spacing_x=hole_spacing_x,
    hole_spacing_y=hole_spacing_y,
    hole_offset_x=hole_offset_x,
    hole_offset_y=hole_offset_y,
)

# Build part
result = LMountBracket(cq.Workplane("XY"), measures).model