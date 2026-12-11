# irec-27-calc

Calc package for structural analysis of North Seattle College's IREC 2027 rocket.

# Usage

_Note_: relies on `uv` package manager.

1. Run `uv sync` to sync dependencies. 
2. Run `uv run jupyter lab` to start the jupyter server.

# Data

Sim data exported from OpenRocket is stored in the `data` directory. The low wind sim export has winds of 2m/s while the high wind sim has windows of 8m/s. Both export files are launched at 8 degrees of vertical - although we should include one launches at 4 degrees off vertical. Both within the DTEG margin of error for launch angle.

The parser assumes default formatting settings, with all fields included.

Parameters of interest can be tweaked in the `src/irec_27_calc/params.py` file. These include things like component dimensions and file names.
