"""Open a visual Cartpole export with an initial pole displacement."""
import sys
from pathlib import Path
from tempfile import TemporaryDirectory
from zipfile import ZipFile

import mujoco
import mujoco.viewer


def load(path):
    model = mujoco.MjModel.from_xml_path(str(path))
    if not model.ngeom:
        raise SystemExit("Export again with Dynamics only unchecked.")
    data = mujoco.MjData(model)
    data.qpos[1] = 0.45
    mujoco.mj_forward(model, data)
    return model, data


if __name__ == "__main__":
    with TemporaryDirectory() as folder:
        if len(sys.argv) > 1:
            path = Path(sys.argv[1])
        else:
            with ZipFile(Path(__file__).with_name("Cartpole-full.zip")) as archive:
                archive.extractall(folder)
            path = Path(folder) / "full.xml"
        model, data = load(path)
        mujoco.viewer.launch(model=model, data=data)
