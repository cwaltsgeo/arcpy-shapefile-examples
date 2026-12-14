# arcpy-shapefile-examples

Convert odd spatial formats to shapefiles with arcpy.

| Script | Input | Output |
| --- | --- | --- |
| `csv_to_shapefile.py` | `data/cities.csv` (lat/lon columns) | points |
| `txt_to_shapefile.py` | `data/track.txt` (`lon lat` per line) | polyline |
| `tle_to_shapefile.py` | `data/iss.tle` (two-line element set) | ground track points |
| `grib2_to_shapefile.py` | `data/gfs.grib2` (weather grid) | grid cell points (`grid_code` = temperature in Kelvin) |

## Two patterns

**1. arcpy can read the file natively: use its tools.**
- Tables: a delimited file with a header row and coordinate columns goes straight through `arcpy.management.XYTableToPoint`. `.csv` and `.txt` are read as comma-delimited, `.tab` as tab-delimited. See `csv_to_shapefile.py`.
- Rasters: GRIB2 opens as a multidimensional raster. Pick a variable with `arcpy.md.MakeMultidimensionalRasterLayer`, then `arcpy.conversion.RasterToPoint`. See `grib2_to_shapefile.py`.
- Check for a built-in converter before writing your own: GPX (`GPXtoFeatures`), KML (`KMLToLayer`) and GeoJSON (`JSONToFeatures`) each have one in `arcpy.conversion`.

**2. arcpy can't read the file: get the coordinates in Python, then write them with a cursor.**

```
coordinates = <read or calculate them from the file>
CreateFeatureclass -> AddField (optional) -> InsertCursor
```

Only the first step changes between formats. `txt_to_shapefile.py` reads the coordinates straight from the file (`track.txt` is space-delimited with no header, so arcpy can't read it as a table); `tle_to_shapefile.py` calculates them from orbital elements with Skyfield. The same approach works for NMEA logs, fixed-width text or a custom log format.

## Running

Requires ArcGIS Pro (tested on 3.7.3). No extensions are needed.

Open the **Python Command Prompt** (Start > ArcGIS > Python Command Prompt), `cd` to this folder and run:

```
python csv_to_shapefile.py
```

Each script reads its sample file from `data/` and writes a shapefile to `output/`.

### TLE example setup

`tle_to_shapefile.py` uses [Skyfield](https://rhodesmill.org/skyfield/) (SGP4) to calculate the satellite's positions. Esri advises against modifying the default `arcgispro-py3` environment, so use a cloned environment. Esri's [Package Manager](https://doc.esri.com/en/arcgis-pro/latest/arcpy/get-started/what-is-conda.html) page explains how to create one. Cloning may need to download packages and can take a long time.

Then, in the Python Command Prompt:

```
activate <your-clone>
pip install skyfield
python tle_to_shapefile.py
```

## Sample data

- `data/gfs.grib2`: NOAA GFS 0.25° analysis (2 m temperature and relative humidity over the continental US, 2026-11-29 00Z), downloaded from [NOMADS](https://nomads.ncep.noaa.gov/).
- `data/iss.tle`: an ISS element set from 2008, so the ground track is for 2008-09-20. [CelesTrak](https://celestrak.org/) publishes current TLEs.

## Docs

- [XY Table To Point](https://doc.esri.com/en/arcgis-pro/latest/tool-reference/data-management/xy-table-to-point.html): table formats and delimiters
- [InsertCursor](https://doc.esri.com/en/arcgis-pro/latest/arcpy/data-access/insertcursor-class.html): `SHAPE@XY` vs `SHAPE@`
- [Write geometries](https://doc.esri.com/en/arcgis-pro/latest/arcpy/get-started/writing-geometries.html): building points, lines and polygons
- [Raster](https://doc.esri.com/en/arcgis-pro/latest/arcpy/classes/raster-object.html): multidimensional rasters and `variableNames`
- [Make Multidimensional Raster Layer](https://doc.esri.com/en/arcgis-pro/latest/tool-reference/multidimension/make-multidimensional-raster-layer.html): picking a variable
- [Raster To Point](https://doc.esri.com/en/arcgis-pro/latest/tool-reference/conversion/raster-to-point.html)
- [Geoprocessing considerations for shapefile output](https://doc.esri.com/en/arcgis-pro/latest/tool-reference/appendices/geoprocessing-considerations-for-shapefile-output.html): 10-character field names, no time in date fields, no nulls
- [Package Manager](https://doc.esri.com/en/arcgis-pro/latest/arcpy/get-started/what-is-conda.html): cloning the Python environment
- [Skyfield: Earth Satellites](https://rhodesmill.org/skyfield/earth-satellites.html)
