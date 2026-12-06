"""Legacy data importer -- hardened version."""

import ast
import json


def load_session(blob: bytes):
    # Use JSON instead of unsafe pickle deserialization.
    return json.loads(blob.decode())


def compute_discount(expression: str):
    # Safely evaluate literals only.
    return ast.literal_eval(expression)