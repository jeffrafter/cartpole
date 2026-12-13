"""Validate exported connector envelopes and nominal insertion in CadQuery."""
from pathlib import Path
import cadquery as cq

cad = Path(__file__).resolve().parents[1] / "boundary/hardware/cad"


def check_pair(female, male, width, depth, f_length, m_length, insertion):
    parts = []
    for key, length in [(female, f_length), (male, m_length)]:
        part = cq.importers.importStep(str(cad / (key + ".step"))).val()
        assert part.isValid(), key
        bounds = part.BoundingBox()
        actual = bounds.xlen, bounds.ylen, bounds.zlen
        assert all(abs(a-b) < 0.01 for a, b in zip(actual, (width, depth, length))), (key, actual)
        parts.append(part)

    socket, plug = parts
    distance = f_length + m_length - insertion
    aligned = plug.rotate((0, 0, 0), (1, 0, 0), 180).translate((0, 0, distance))
    # A clearance check of the illustrative solids, not a tolerance analysis.
    overlap = socket.intersect(aligned).Volume()
    assert overlap < 1e-5, (female, male, overlap)


if __name__ == "__main__":
    check_pair("xt30u-f", "xt30u-m", 10.2, 5.2, 12.4, 13.7, 6)
    check_pair("B0747MW9RX-female", "B0747MW9RX-male", 11.9, 4.9, 15.4, 14.4, 6.4)
    check_pair("B0893CGLP7-female", "B0893CGLP7-male", 20.8, 9.9, 31.1, 31.1, 13.1)
