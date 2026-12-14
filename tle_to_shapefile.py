"""TLE (two-line element set) -> ground track point shapefile."""
import os
from datetime import timedelta

import arcpy
from skyfield.api import load, wgs84

# Paths (relative to this script); allow re-running over old output
here = os.path.dirname(os.path.abspath(__file__))
out_dir = os.path.join(here, "output")
os.makedirs(out_dir, exist_ok=True)
arcpy.env.overwriteOutput = True

tle_file = os.path.join(here, "data", "iss.tle")
out_shp = os.path.join(out_dir, "iss_ground_track.shp")
sr = arcpy.SpatialReference(4326)  # WGS84
minutes = 180

# Load the first satellite in the TLE file
sat = load.tle_file(tle_file)[0]

# Create an empty point shapefile. TIME is text because shapefile date fields can't hold a time of day
arcpy.management.CreateFeatureclass(out_dir, os.path.basename(out_shp), "POINT", spatial_reference=sr)
arcpy.management.AddField(out_shp, "TIME", "TEXT", field_length=20)

# Each minute from the TLE epoch, write the point on Earth directly below the satellite
with arcpy.da.InsertCursor(out_shp, ["SHAPE@XY", "TIME"]) as cursor:
    for i in range(minutes):
        t = sat.epoch + timedelta(minutes=i)
        point = wgs84.subpoint_of(sat.at(t))
        cursor.insertRow([(point.longitude.degrees, point.latitude.degrees), t.utc_iso()])

print(f"Wrote {out_shp}")
