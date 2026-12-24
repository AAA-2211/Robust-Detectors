"""Shared paths for the handover notebook and live block selection."""
import json
import os
from pathlib import Path

import pandas as pd

DATA = Path(os.environ.get("A2_DATA", "data"))
OUT = Path("results")
OUT.mkdir(exist_ok=True)
