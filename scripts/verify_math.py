"""Run the reusable mathematical checks for the formal items in isolated namespaces."""
from pathlib import Path
from runpy import run_path


if __name__ == "__main__":
    for script in sorted(Path(__file__).with_name("checks").glob("*.py")):
        print(f"Checking {script.stem}", flush=True)
        run_path(str(script), run_name="__main__")
