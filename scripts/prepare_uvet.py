"""Read a pinned Criteo UVET CSV on stdin and write licensed CSV.gz release parts."""

import argparse
from contextlib import ExitStack
import gzip
import hashlib
from pathlib import Path
import sys
from tempfile import TemporaryDirectory

# huggingface.co/datasets/criteo/uvet-benchmark at d2701b0d23e1d30942c44e24bed0d88fbde23281
SOURCES = {
    "train": "c5871e9c6e97fb4aea17777979380420ab25947de0051f8338b37d1b240524fc",
    "test": "d5c4a02965e0d191e0423f73c1735cb3a636a146c155cfcecabd6c9ab8592e4d",
}
EXPECTED_ROWS = {"train": 43_354_280, "validation": 21_677_140, "test": 21_677_141}
ROWS_PER_PART = 5_000_000


class Partition:
    def __init__(self, directory, split, header):
        self.directory = directory
        self.split = split
        self.header = header
        self.rows = 0
        self.files = ExitStack()

    def write(self, rows):
        while rows:
            position = self.rows % ROWS_PER_PART
            if position == 0:
                self.files.close()
                number = self.rows // ROWS_PER_PART + 1
                path = self.directory / f"uvet-{self.split}-{number:02}.csv.gz"
                raw = self.files.enter_context(path.open("xb"))
                self.stream = self.files.enter_context(
                    gzip.GzipFile(filename="", fileobj=raw, mode="wb", compresslevel=1, mtime=0)
                )
                self.stream.write(self.header)
            count = min(len(rows), ROWS_PER_PART - position)
            self.stream.write(b"".join(rows[:count]))
            self.rows += count
            rows = rows[count:]


def prepare(source, destination):
    reader = sys.stdin.buffer
    header = reader.readline()
    has_validation = source == "train"
    expected = b",f3,f0,f1,f4,f2,policy,spend,value" + (b",is_val" if has_validation else b"")
    if header.rstrip() != expected:
        raise ValueError("Unexpected source CSV header")
    digest = hashlib.sha256(header)
    splits = ("train", "validation") if has_validation else ("test",)
    with ExitStack() as stack:
        partitions = {name: Partition(destination, name, header) for name in splits}
        for partition in partitions.values():
            stack.callback(partition.files.close)
        while lines := reader.readlines(4 * 1024 * 1024):
            digest.update(b"".join(lines))
            if has_validation:
                train = [line for line in lines if line.endswith(b",0\n")]
                val = [line for line in lines if line.endswith(b",1\n")]
                if len(train) + len(val) != len(lines):
                    raise ValueError("Unexpected is_val flag")
                partitions["train"].write(train)
                partitions["validation"].write(val)
            else:
                partitions["test"].write(lines)
    if digest.hexdigest() != SOURCES[source]:
        raise ValueError("Source SHA-256 mismatch")
    for split, partition in partitions.items():
        if partition.rows != EXPECTED_ROWS[split]:
            raise ValueError(f"Unexpected row count for {split}: {partition.rows}")
        print(f"{split}: {partition.rows:,} rows")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", choices=SOURCES)
    parser.add_argument("destination", type=Path, help="Existing directory for new output files")
    args = parser.parse_args()
    with TemporaryDirectory(dir=args.destination) as tmp:
        staging = Path(tmp)
        prepare(args.source, staging)
        parts = sorted(staging.glob("*.csv.gz"))
        for part in parts:
            if (args.destination / part.name).exists():
                raise FileExistsError(args.destination / part.name)
        for part in parts:
            part.rename(args.destination / part.name)
