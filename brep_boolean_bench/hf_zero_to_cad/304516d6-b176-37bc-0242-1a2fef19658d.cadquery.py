import cadquery as cq

class Measures:
    def __init__(self,
                 leg1_length=80.0,
                 leg2_length=60.0,
                 bracket_width=12.0,
                 base_thickness=10.0,
                 step_length=20.0,
                 step_reduction=4.0,
                 rib_thickness=6.0,
                 edge_clearance=8.0,
                 hole_diameter=5.0,
                 cbore_diameter=8.0,
                 cbore_depth=2.0,
                 chamfer_distance=1.0):
        self.leg1_length = leg1_length
        self.leg2_length = leg2_length
        self.bracket_width = bracket_width
        self.base_thickness = base_thickness
        self.step_length = step_length
        self.step_reduction = step_reduction
        self.rib_thickness = rib_thickness
        self.edge_clearance = edge_clearance
        self.hole_diameter = hole_diameter
        self.cbore_diameter = cbore_diameter
        self.cbore_depth = cbore_depth
        self.chamfer_distance = chamfer_distance
        # Derived spacing for three holes on each leg
        self.leg1_hole_spacing = (self.leg1_length - 2 * self.edge_clearance) / 2
        self.leg2_hole_spacing = (self.leg2_length - 2 * self.edge_clearance) / 2

class LBracketMount:
    def __init__(self, workplane, measures):
        self.model = workplane
        self.measures = measures
        self.build()

    def build(self):
        m = self.measures
        # Base leg1 along X
        leg1 = (
            cq.Workplane("XY")
            .box(m.leg1_length, m.bracket_width, m.base_thickness)
            .translate((m.leg1_length / 2, m.bracket_width / 2, m.base_thickness / 2))
        )
        # Base leg2 along Y
        leg2 = (
            cq.Workplane("XY")
            .box(m.bracket_width, m.leg2_length, m.base_thickness)
            .translate((m.bracket_width / 2, m.leg2_length / 2, m.base_thickness / 2))
        )
        # Union legs
        body = leg1.union(leg2)
        # Step pocket on leg1 outer end
        step1 = (
            cq.Workplane("XY")
            .box(m.step_length, m.bracket_width, m.base_thickness - m.step_reduction)
            .translate((m.leg1_length - m.step_length / 2, m.bracket_width / 2, (m.base_thickness - m.step_reduction) / 2))
        )
        # Step pocket on leg2 outer end
        step2 = (
            cq.Workplane("XY")
            .box(m.bracket_width, m.step_length, m.base_thickness - m.step_reduction)
            .translate((m.bracket_width / 2, m.leg2_length - m.step_length / 2, (m.base_thickness - m.step_reduction) / 2))
        )
        body = body.cut(step1).cut(step2)
        # Reinforcement rib at inner corner
        rib = (
            cq.Workplane("XY")
            .box(m.rib_thickness, m.rib_thickness, m.base_thickness)
            .translate((m.rib_thickness / 2, m.rib_thickness / 2, m.base_thickness / 2))
        )
        body = body.union(rib)
        # Countersunk holes on leg1
        body = (
            body.faces(">Z")
            .workplane()
            .moveTo(m.edge_clearance + m.leg1_hole_spacing / 2, m.bracket_width / 2)
            .rarray(m.leg1_hole_spacing, 0, 3, 1)
            .cboreHole(m.hole_diameter, m.cbore_diameter, m.cbore_depth)
        )
        # Countersunk holes on leg2
        body = (
            body.faces(">Z")
            .workplane()
            .moveTo(m.bracket_width / 2, m.edge_clearance + m.leg2_hole_spacing / 2)
            .rarray(0, m.leg2_hole_spacing, 1, 3)
            .cboreHole(m.hole_diameter, m.cbore_diameter, m.cbore_depth)
        )
        # Chamfer outer edges
        body = body.edges("|Z").chamfer(m.chamfer_distance)
        self.model = body

# Create the part
measures = Measures()
result = LBracketMount(cq.Workplane("XY"), measures).model
