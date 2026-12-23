import cadquery as cq

# Parameters
sphere_diameter = 80.0
shell_thickness = 2.0
base_cut_height = sphere_diameter / 2
hole_diameter = 5.0
hole_pitch = 15.0
hole_rows = 3
hole_columns = 4
rim_chamfer = 0.5

class ThinDomeShell:
    def __init__(self, diameter, thickness, base_height, hole_d, pitch, rows, cols, chamfer):
        self.diameter = diameter
        self.thickness = thickness
        self.base_height = base_height
        self.hole_diameter = hole_d
        self.pitch = pitch
        self.rows = rows
        self.cols = cols
        self.chamfer = chamfer

    def model(self):
        solid_sphere = cq.Workplane("XY").sphere(self.diameter / 2)
        thin_shell = solid_sphere.shell(self.thickness)
        cut_box = cq.Workplane("XY").box(self.diameter, self.diameter, self.base_height, centered=(True, True, False))
        dome = thin_shell.intersect(cut_box)
        # Chamfer a single representative edge (the rim)
        dome = dome.edges().first().chamfer(self.chamfer)
        hole_plane = dome.faces(">Z").workplane()
        patterned = (
            hole_plane
            .rarray(self.pitch, self.pitch, self.cols, self.rows, center=True)
            .hole(self.hole_diameter)
        )
        return patterned

result = ThinDomeShell(
    diameter=sphere_diameter,
    thickness=shell_thickness,
    base_height=base_cut_height,
    hole_d=hole_diameter,
    pitch=hole_pitch,
    rows=hole_rows,
    cols=hole_columns,
    chamfer=rim_chamfer
).model()
