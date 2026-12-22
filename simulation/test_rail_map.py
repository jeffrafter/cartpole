import csv
import subprocess
import tempfile
import unittest
from pathlib import Path
import numpy as np
from rail_map import COLUMNS, VISITS, analyze, table


class RailTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.path = Path(temp.name) / "RailMap.csv"

    def generate(self, center, offset=0):
        rng = np.random.default_rng(43)
        with self.path.open("w") as f:
            writer = csv.writer(f)
            writer.writerow(COLUMNS)
            for i, x in enumerate(VISITS):
                for ms in range(2000, 8000, 10):
                    t = ms / 1000
                    raw = (
                        center
                        + x / 3000
                        + (offset if i >= 9 else 0)
                        + 30 * np.exp(-0.04 * t) * np.cos(4.215 * t + i)
                        + rng.normal(0, 0.5)
                    )
                    writer.writerow([52788, i, x, ms, round(raw) % 4096])

    def test_hanging_wrap(self):
        self.generate(0)
        for x, _, _, up, *_ in table(self.path):
            self.assertAlmostEqual(up, 2048 + x / 3000, delta=0.15)

    def test_header(self):
        self.generate(2048)
        analyze(self.path)
        src = self.path.with_suffix(".cpp")
        src.write_text("""#include "RailMap.h"
#include <cassert>
int main(){
  assert(fabs(RailMap::errorDeg(0,0))<.02);
  assert(fabs(RailMap::errorDeg(-3000,4095))<.02);
  assert(fabs(RailMap::errorDeg(30000,8))<.02);
  assert(RailMap::errorDeg(0,2)>.15);
}""")
        exe = src.with_suffix("")
        subprocess.run(["c++", "-std=c++11", src, "-o", exe], check=True)
        subprocess.run([exe], check=True)

    def test_disagreement(self):
        self.generate(693, 5)
        with self.assertRaisesRegex(ValueError, "Repeat readings"):
            analyze(self.path)
        self.assertFalse(self.path.with_suffix(".h").exists())

    def test_retry_only_empty_capture(self):
        from rail_map import empty_capture

        self.assertTrue(empty_capture(self.path))
        with self.path.open("w") as f:
            csv.writer(f).writerow(COLUMNS)
        self.assertTrue(empty_capture(self.path))
        with self.path.open("a") as f:
            f.write("52788,0,-24000,2000,694\n")
        self.assertFalse(empty_capture(self.path))

    def test_switch_debounce(self):
        source = (Path(__file__).parent / "RailMap/RailMap.ino").read_text()
        switch = source[
            source.index("struct SwitchInput") : source.index("SwitchInput rightInput")
        ]
        src = self.path.with_suffix(".cpp")
        src.write_text(
            "#include <stdint.h>\n#include <cassert>\n"
            + switch
            + """
int main() {
  SwitchInput pin;
  for(int i=0;i<100;++i) assert(!pin.active(true,100));
  assert(!pin.active(true,101));
  assert(!pin.active(false,102));
  assert(!pin.active(true,103));
  assert(!pin.active(true,104));
  assert(pin.active(true,105));
  assert(!pin.active(false,106));
}
"""
        )
        exe = src.with_suffix("")
        subprocess.run(["c++", "-std=c++11", src, "-o", exe], check=True)
        subprocess.run([exe], check=True)
