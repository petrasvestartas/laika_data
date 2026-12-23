import cadquery as cq

# Parameters
bracket_width = 80.0
bracket_height = 70.0
flange_thickness = 12.0
web_thickness = 10.0
bracket_depth = 20.0
wall_thickness = 2.0
chamfer_size = 1.0
hole_diameter = 4.0
hole_spacing_y = 15.0
hole_spacing_x = 20.0
num_holes_y = 3
num_holes_x = 2
gusset_height = 30.0
gusset_width = 40.0
gusset_thickness = 4.0

class TBracket:
    def __init__(self):
        pass
    def build(self):
        # Base T profile sketch on XY plane
        profile = (
            cq.Workplane("XY")
            .moveTo(-bracket_width/2, 0)
            .lineTo(bracket_width/2, 0)
            .lineTo(bracket_width/2, flange_thickness)
            .lineTo(web_thickness/2, flange_thickness)
            .lineTo(web_thickness/2, bracket_height)
            .lineTo(-web_thickness/2, bracket_height)
            .lineTo(-web_thickness/2, flange_thickness)
            .lineTo(-bracket_width/2, flange_thickness)
            .close()
        )
        solid = profile.extrude(bracket_depth)
        # Create thin-walled shell
        shell_body = solid.shell(wall_thickness)
        # Add gusset on back face (-Y) by extruding inward (negative)
        gusset = (
            shell_body.faces("<Y")
            .workplane(centerOption="CenterOfMass")
            .moveTo(0, flange_thickness)
            .lineTo(-gusset_width/2, flange_thickness)
            .lineTo(gusset_width/2, flange_thickness)
            .lineTo(0, flange_thickness + gusset_height)
            .close()
            .extrude(-gusset_thickness)
        )
        combined = shell_body.union(gusset)
        # Chamfer outer vertical edges
        combined = combined.edges("|Z").chamfer(chamfer_size)
        # Patterned holes on front face (+Y)
        final = (
            combined.faces(">Y")
            .workplane(centerOption="CenterOfMass")
            .center(0, flange_thickness + (bracket_height - flange_thickness)/2)
            .rarray(hole_spacing_x, hole_spacing_y, num_holes_x, num_holes_y)
            .hole(hole_diameter)
        )
        return final

result = TBracket().build()
