"""Install the pinned axe-core browser testing dependency."""

from pathlib import Path
from urllib.request import urlopen
import base64
import hashlib
import io
import sys
import tarfile

VERSION = "4.14.0"
CHECKSUM = "IMCf4Veoo0ow4kGqofza3mV3NPCKs3ns++t9RcxG6Hg="
FILES = ("axe.min.js", "LICENSE", "LICENSE-3RD-PARTY.txt")


def verify(content):
    digest = base64.b64encode(
        hashlib.sha256(content).digest()
    ).decode()

    if digest != CHECKSUM:
        raise SystemExit("STOP: axe-core checksum mismatch.")


def main():
    if sys.prefix == sys.base_prefix:
        raise SystemExit("STOP: Run inside the project virtual environment.")

    target = Path(sys.prefix) / "share/axe-core" / VERSION

    if target.exists():
        if not all((target / name).is_file() for name in FILES):
            raise SystemExit("STOP: Incomplete existing installation.")

        verify((target / "axe.min.js").read_bytes())
        print(f"PASS: axe-core {VERSION} already installed and verified.")
        return

    url = f"https://registry.npmjs.org/axe-core/-/axe-core-{VERSION}.tgz"

    with urlopen(url, timeout=60) as response:
        archive = response.read()

    with tarfile.open(fileobj=io.BytesIO(archive), mode="r:gz") as package:
        files = {
            name: package.extractfile(f"package/{name}").read()
            for name in FILES
        }

    verify(files["axe.min.js"])

    target.mkdir(parents=True)
    for name, content in files.items():
        (target / name).write_bytes(content)

    print(f"PASS: axe-core {VERSION} installed and verified.")


if __name__ == "__main__":
    main()
