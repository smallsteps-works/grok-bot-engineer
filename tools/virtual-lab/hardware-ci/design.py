"""Illustrative parametric part for the Hardware CI recipe. Not a product."""
import cadquery as cq

OUTER = (30.0, 20.0, 12.0)  # mm
WALL = 2.0  # mm
HOLE = 4.0  # mm
PIN_RADIUS = 1.8  # mm, clearance pin in the hole
DENSITY_G_CM3 = 1.24  # PLA nominal, assumed

def build():
    outer = cq.Workplane("XY").box(*OUTER)
    inner = (
        cq.Workplane("XY")
        .box(OUTER[0] - 2 * WALL, OUTER[1] - 2 * WALL, OUTER[2] - WALL)
        .translate((0, 0, WALL / 2))
    )
    shell = outer.cut(inner)
    return shell.faces(">Z").workplane().hole(HOLE)

def pin():
    # Box is centered on XY, so z runs from -OUTER[2]/2 to +OUTER[2]/2.
    return cq.Workplane("XY").workplane(offset=-OUTER[2] / 2).circle(PIN_RADIUS).extrude(OUTER[2])
