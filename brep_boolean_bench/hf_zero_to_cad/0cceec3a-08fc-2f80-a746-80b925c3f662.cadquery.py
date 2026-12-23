import cadquery as cq

plate_length = 100.0
plate_width = 70.0
plate_thickness = 8.0
vent_slot_width = 10.0
vent_slot_height = 45.0
vent_gap = 4.0
pin_diameter = 5.0
pin_height = 12.0
pin_rows = 2
pin_cols = 4
pin_spacing_x = 20.0
pin_spacing_y = 20.0
edge_chamfer = 1.0

class FlatPlatePart:
    def __init__(self):
        self.base = None
        self.result = None
    def create_base(self):
        self.base = (
            cq.Workplane("XY")
            .rect(plate_length, plate_width)
            .extrude(plate_thickness)
        )
        slot_centers = [(-vent_gap/2 - vent_slot_width/2, 0), (vent_gap/2 + vent_slot_width/2, 0)]
        self.base = (
            self.base
            .faces(">Z")
            .workplane()
            .pushPoints(slot_centers)
            .rect(vent_slot_width, vent_slot_height)
            .cutBlind(-plate_thickness)
        )
        self.base = self.base.edges().chamfer(edge_chamfer)
    def add_pins(self):
        slot_centers = []
        start_x = -plate_length/2 + pin_spacing_x
        start_y = -plate_width/2 + pin_spacing_y
        for i in range(pin_cols):
            for j in range(pin_rows):
                px = start_x + i*pin_spacing_x
                py = start_y + j*pin_spacing_y
                slot_centers.append((px, py))
        self.base = (
            self.base
            .faces("<Z")
            .workplane()
            .pushPoints(slot_centers)
            .circle(pin_diameter/2)
            .extrude(-pin_height)
        )
    def build(self):
        self.create_base()
        self.add_pins()
        self.result = self.base
        return self.result

result = FlatPlatePart().build()
