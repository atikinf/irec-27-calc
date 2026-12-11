Efrom pathlib import Path
import math

ROOT = Path(__file__).resolve().parents[2]   # project root
DATA = ROOT / "data"

OR_SIM_EXPORT_LOW_WIND = DATA / "ork_sim_low_wind.csv"
OR_SIM_EXPORT_HIGH_WIND = DATA / "ork_sim_high_wind.csv"
RAS_AERO_EXPORT = DATA / "rasaero_aero.csv"

CLEANED_DATA_EXPORT_LW = DATA / "clean_low_wind.csv"
CLEANED_DATA_EXPORT_HW = DATA / "clean_high_wind.csv"

# e.g. 0.5 means a single fillet is 0.5 inches on a single face
FILLET_SIZE_INCHES = 0.5 

CENTERING_RING_THICKNESS_INCHES = 1/8
CENTERING_RING_ID_INCHES = 4.01
CENTERING_RING_OD_INCHES = 6

EJECTION_PSI = 15
BULKHEAD_AREA_INCHES_SQ = 3**2 * math.pi