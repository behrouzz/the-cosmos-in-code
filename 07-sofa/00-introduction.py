"""The Cosmos in Code: Chapter 7, Standards of Fundamental Astronomy (SOFA)

Section: SOFA and pyerfa
"""

# %%
import erfa

print("pyerfa", erfa.__version__, "- ERFA", erfa.version.erfa_version)


# %%
# 2000 January 1, 12:00:00 UTC
utc1, utc2 = erfa.dtf2d("UTC", 2000, 1, 1, 12, 0, 0.0)

# here we pretend that UT1 = UTC (they differ by less than a second)
era = erfa.era00(utc1, utc2)
deg = era * erfa.DR2D
print(f"Earth rotation angle: {deg:.6f} degrees = {deg / 15:.6f} hours")
