"""Part: a washer. Replace the settings and geometry with your own.

Open in CQ-editor and press F5, or run with python to write part.stl / part.step.
All dimensions are in mm.
"""
import cadquery as cq

outer_diameter = 20.0  # across the part
hole_diameter = 6.0    # through the middle
thickness = 4.0        # height on the bed

if not 0 < hole_diameter < outer_diameter:
    raise ValueError(f"hole_diameter must be between 0 and {outer_diameter:g}")
if thickness <= 0:
    raise ValueError("thickness must be greater than 0")

# The bottom face sits on the bed at Z=0
part = cq.Workplane("XY").circle(outer_diameter / 2).circle(hole_diameter / 2).extrude(thickness)

if "show_object" in globals():  # running inside CQ-editor
    show_object(part, name="part")
else:
    cq.exporters.export(part, "part.step")
    cq.exporters.export(part, "part.stl", tolerance=0.01, angularTolerance=0.1)
    print(f"valid: {part.val().isValid()}, solids: {part.solids().size()}")
