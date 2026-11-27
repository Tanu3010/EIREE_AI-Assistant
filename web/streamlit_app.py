import sys
import runpy
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parent.parent

sys.path.insert(0, str(ROOT_DIR))

runpy.run_path(
    str(ROOT_DIR / "streamlit_app.py"),
    run_name="__main__"
)