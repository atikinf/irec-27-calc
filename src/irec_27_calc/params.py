from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]   # project root
DATA = ROOT / "data"

OR_SIM_EXPORT = DATA / "openrocket_sim.csv"
RAS_AERO_EXPORT = DATA / "rasaero_aero.csv"

CLEANED_DATA_EXPORT = DATA / "clean.csv"