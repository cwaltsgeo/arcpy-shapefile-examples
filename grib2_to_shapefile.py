"""GRIB2 weather grid -> point shapefile."""
import os

import arcpy

# Paths (relative to this script); allow re-running over old output
here = os.path.dirname(os.path.abspath(__file__))
out_dir = os.path.join(here, "output")
os.makedirs(out_dir, exist_ok=True)
arcpy.env.overwriteOutput = True

grib_file = os.path.join(here, "data", "gfs.grib2")
out_shp = os.path.join(out_dir, "gfs_temperature.shp")

# Open as multidimensional (True) so every variable in the file is visible
raster = arcpy.Raster(grib_file, True)
for var in raster.variableNames:
    print(var, "-", raster.getVariableAttributes(var)["description"])

# The GRIB's lat/lon are on a sphere; write the output as WGS84 like the other examples
arcpy.env.outputCoordinateSystem = arcpy.SpatialReference(4326)

# Pick one variable, then turn each grid cell into a point (temperature in Kelvin goes in "grid_code")
arcpy.md.MakeMultidimensionalRasterLayer(grib_file, "temperature", variables="TMP@HTGL")
arcpy.conversion.RasterToPoint("temperature", out_shp)

print(f"Wrote {out_shp}")
