# irec-27-calc

Calc package for structural analysis of North Seattle College's IREC 2027 rocket.

# Usage

_Note_: relies on `uv` package manager.

1. Run `uv sync` to sync dependencies. 
2. Run `uv run jupyter lab` to start the jupyter server.

# Data

Sim data exported from OpenRocket is stored in the `data` directory. The parser assumes default settings, with all fields included.

Parameters of interest can be tweaked in the `src/irec_27_calc/params.py` file. These include things like component dimensions and file names.
