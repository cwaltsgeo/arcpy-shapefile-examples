"""Text file of "lon lat" lines -> polyline shapefile."""
import os

import arcpy

# Paths (relative to this script); allow re-running over old output
here = os.path.dirname(os.path.abspath(__file__))
out_dir = os.path.join(here, "output")
os.makedirs(out_dir, exist_ok=True)
arcpy.env.overwriteOutput = True

txt_file = os.path.join(here, "data", "track.txt")
out_shp = os.path.join(out_dir, "track.shp")
sr = arcpy.SpatialReference(4326)  # WGS84

# Read each line into a point, skipping blank lines
points = arcpy.Array()
with open(txt_file) as f:
    for line in f:
        if line.strip():
            lon, lat = line.split()
            points.add(arcpy.Point(float(lon), float(lat)))

# Create an empty polyline shapefile
arcpy.management.CreateFeatureclass(out_dir, os.path.basename(out_shp), "POLYLINE", spatial_reference=sr)

# Join the points into one line and write it
with arcpy.da.InsertCursor(out_shp, ["SHAPE@"]) as cursor:
    cursor.insertRow([arcpy.Polyline(points, sr)])

print(f"Wrote {out_shp}")
