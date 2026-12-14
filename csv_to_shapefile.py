"""CSV with lat/lon columns -> point shapefile."""
import os

import arcpy

# Paths (relative to this script); allow re-running over old output
here = os.path.dirname(os.path.abspath(__file__))
os.makedirs(os.path.join(here, "output"), exist_ok=True)
arcpy.env.overwriteOutput = True

csv_file = os.path.join(here, "data", "cities.csv")
out_shp = os.path.join(here, "output", "cities.shp")

# arcpy reads the CSV as a table, so one tool builds the points (WGS84)
arcpy.management.XYTableToPoint(
    csv_file, out_shp, x_field="lon", y_field="lat",
    coordinate_system=arcpy.SpatialReference(4326),
)

print(f"Wrote {out_shp}")
