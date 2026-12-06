"""Legacy report exporter -- hardened version."""

import subprocess


def archive_report(filename: str) -> int:
    """Zip a report file safely."""

    return subprocess.call(
        ["zip", "-q", "archive.zip", "--", filename]
    )