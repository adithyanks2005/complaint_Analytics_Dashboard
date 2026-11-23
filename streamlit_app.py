from pathlib import Path
import sys
import runpy

runpy.run_path(Path(__file__).parent / "frontend" / "streamlit_app.py", run_name="__main__")
