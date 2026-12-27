"""Build the full Michigan v1 mirror from the Yale TAB response, including its header."""
import gzip
import hashlib
from pathlib import Path
import sys

SOURCE_SHA256 = "05807bcbedaacf02ec6e6838e1b9c9b2fc99ad9d8c63f80c162991970044c6ce"


def main():
    source = Path(sys.argv[1]).read_bytes()
    if hashlib.sha256(source).hexdigest() != SOURCE_SHA256:
        raise SystemExit("Unexpected TAB. Check Yale Dataverse V2, file 42238, including the header.")
    target = Path(sys.argv[2])
    with target.open("xb") as stream:
        with gzip.GzipFile(filename="", mode="wb", fileobj=stream, mtime=0, compresslevel=9) as output:
            output.write(source)
    if gzip.decompress(target.read_bytes()) != source:
        raise SystemExit("Gzip round trip failed")


if __name__ == "__main__":
    main()
