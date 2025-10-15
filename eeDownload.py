import ee
import ee.mapclient

# You'll need to authenticate and initialize Earth Engine
# This will open a new browser tab for you to log in and get an authentication code.
ee.Authenticate()

# --- IMPORTANT ---
# You must replace 'your-project-id-here' with your actual Google Cloud Project ID.
# You can find this ID in the Google Cloud Console or the Earth Engine Code Editor.
ee.Initialize(project='ultra-heading-475223-n1')

# Define the area of interest (AOI) for Santa Cruz, CA.
# This is a bounding box around the city.
santa_cruz_aoi = ee.Geometry.Rectangle([-122.1, 36.9, -121.9, 37.1])

# --- Satellite Image ---

# Load the Sentinel-2 satellite image collection.
# This collection provides high-resolution multispectral imagery.
sentinel_collection = ee.ImageCollection('COPERNICUS/S2_SR')

# Filter the collection for recent, cloud-free images over the AOI.
recent_image = sentinel_collection.filterBounds(santa_cruz_aoi) \
                                .filterDate('2023-01-01', '2023-12-31') \
                                .sort('CLOUDY_PIXEL_PERCENTAGE') \
                                .first()

# Define visualization parameters for a true-color image.
# These bands correspond to Red, Green, and Blue.
vis_params_true_color = {
    'bands': ['B4', 'B3', 'B2'],
    'min': 0,
    'max': 3000,
    'gamma': 1.4,
}

# Clip the image to the Santa Cruz area of interest.
satellite_image = recent_image.visualize(**vis_params_true_color).clip(santa_cruz_aoi)

# --- Heightmap (Digital Elevation Model) ---

# Load a digital elevation model (DEM).
# The USGS National Elevation Dataset (NED) is a good source for the US.
dem = ee.Image('USGS/NED')

# Define visualization parameters for the heightmap.
# We'll create a grayscale image where darker is lower and lighter is higher.
vis_params_dem = {
    'min': 0,
    'max': 1000,  # Elevation in meters
    'palette': ['000000', 'FFFFFF'] # Black to White
}

# Clip the DEM to the Santa Cruz area and apply visualization.
heightmap_image = dem.visualize(**vis_params_dem).clip(santa_cruz_aoi)


# --- Exporting the Images ---

# Export the satellite image to your Google Drive.
ee.batch.Export.image.toDrive(
    image=satellite_image,
    description='Santa_Cruz_Satellite_Image',
    folder='EarthEngineImages',
    fileNamePrefix='santa_cruz_satellite',
    region=santa_cruz_aoi,
    scale=30,
    fileFormat='GeoTIFF'
).start()

# Export the heightmap image to your Google Drive.
ee.batch.Export.image.toDrive(
    image=heightmap_image,
    description='Santa_Cruz_Heightmap_Image',
    folder='EarthEngineImages',
    fileNamePrefix='santa_cruz_heightmap',
    region=santa_cruz_aoi,
    scale=30,
    fileFormat='GeoTIFF'
).start()

print("Export tasks started. Check the 'Tasks' tab in the Earth Engine Code Editor or your Google Drive folder.")

