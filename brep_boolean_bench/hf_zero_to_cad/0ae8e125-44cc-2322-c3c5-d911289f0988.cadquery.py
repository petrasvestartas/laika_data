import cadquery as cq
block_length = 80.0
block_width = 50.0
block_height = 30.0
circular_cut_radius = 6.0
boss_radius = 10.0
boss_height = 12.0
through_hole_diameter = 8.0
side_hole_diameter = 6.0
side_hole_spacing = 30.0
side_hole_offset = 10.0
top_chamfer = 2.0
rib_height = 5.0
rib_width = 8.0
rib_spacing = 12.0
base_sketch = (cq.Sketch()
               .rect(block_length, block_width, mode='a')
               .circle(circular_cut_radius, mode='s'))
base = cq.Workplane('XY').placeSketch(base_sketch).extrude(block_height)
through_hole = base.faces('>Z').workplane().hole(through_hole_diameter)
boss = (through_hole.faces('>Z')
               .workplane()
               .center(0,0)
               .circle(boss_radius)
               .extrude(boss_height))
side_holes = (boss.faces('<X').workplane()
               .rarray(side_hole_spacing, 1, 2, 1)
               .hole(side_hole_diameter))
rib_pattern = (side_holes.faces('<Z').workplane()
               .rarray(rib_spacing, rib_spacing, int(block_length/rib_spacing), int(block_width/rib_spacing))
               .rect(rib_width, rib_width)
               .cutBlind(-rib_height))
final = rib_pattern.faces('>Z').edges().chamfer(top_chamfer)
result = final