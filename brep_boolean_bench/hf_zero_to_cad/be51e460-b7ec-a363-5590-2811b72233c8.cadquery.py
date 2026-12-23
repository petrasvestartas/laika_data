import cadquery as cq

inner_radius = 20.0
outer_radius = 35.0
width = 15.0
tab_count = 6
tab_radius = 3.0
tab_overlap = 0.5
split_depth = 8.0
split_gap = 2.0
chamfer_distance = 1.0

class GearBearingRetainer:
    def __init__(self, inner_radius, outer_radius, width, tab_count, tab_radius, tab_overlap, split_depth, split_gap, chamfer_distance):
        self.inner_radius = inner_radius
        self.outer_radius = outer_radius
        self.width = width
        self.tab_count = tab_count
        self.tab_radius = tab_radius
        self.tab_overlap = tab_overlap
        self.split_depth = split_depth
        self.split_gap = split_gap
        self.chamfer_distance = chamfer_distance
        self.part = None
    def build_base(self):
        outer = cq.Workplane('XY').circle(self.outer_radius).extrude(self.width)
        inner_cut = cq.Workplane('XY').circle(self.inner_radius).extrude(-self.width)
        self.part = outer.cut(inner_cut)
        self.part = self.part.faces('>Z').edges().chamfer(self.chamfer_distance)
    def add_tabs(self):
        tab_center = self.outer_radius + self.tab_radius - self.tab_overlap
        base_tab = (
            cq.Workplane('XY')
            .center(tab_center, 0)
            .circle(self.tab_radius)
            .extrude(self.width)
        )
        tabs = base_tab
        for i in range(1, self.tab_count):
            angle = 360.0 * i / self.tab_count
            rotated = base_tab.rotate((0,0,0), (0,0,1), angle)
            tabs = tabs.union(rotated)
        self.part = self.part.union(tabs)
    def add_split_cavity(self):
        cut_box = (
            cq.Workplane('XY')
            .center(self.inner_radius + self.split_depth/2, 0)
            .box(self.split_depth, self.split_gap, self.width + 2, centered=True)
        )
        self.part = self.part.cut(cut_box)
    def build(self):
        self.build_base()
        self.add_tabs()
        self.add_split_cavity()
        return self.part

result = GearBearingRetainer(inner_radius, outer_radius, width, tab_count, tab_radius, tab_overlap, split_depth, split_gap, chamfer_distance).build()
