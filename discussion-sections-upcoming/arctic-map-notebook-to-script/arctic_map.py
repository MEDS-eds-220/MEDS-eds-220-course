"""
Map of the number of Arctic communities per country.

Makes a choropleth map of the number of Arctic communities in each country,
showing only the region the data covers (at or above 55°N), and saves it
as a PNG file.

How to run it from a terminal, inside the folder that contains this file:
    conda activate eds220-env
    python arctic_map.py
"""

import pandas as pd
import geopandas as gpd
import matplotlib.pyplot as plt
from shapely.geometry import Point


# ---- Settings ----

# Southern edge of the region covered by the data (degrees north)
LAT_CUTOFF = 55

# Colormap for the number of communities
CMAP = 'YlGnBu'

# File where the map is saved
OUTPUT_FILE = 'arctic_map.png'

# Data sources
COUNTRIES_URL = 'https://naciscdn.org/naturalearth/50m/cultural/ne_50m_admin_0_countries.zip'
COMMUNITIES_URL = 'https://cn.dataone.org/cn/v2/resolve/urn%3Auuid%3Aed7718ae-fb0d-43dd-9270-fbfe80bfc7a4'
COUNTRY_NAMES_URL = 'https://raw.githubusercontent.com/MEDS-eds-220/MEDS-eds-220-course/refs/heads/main/book/chapters/lesson-12-merge-data/country_names.csv'


# ---- 1. Load data ----

# Country polygons, keeping only the columns we need
countries = gpd.read_file(COUNTRIES_URL)
countries.columns = countries.columns.str.lower()
countries = countries[['admin', 'type', 'geometry']]

# Arctic communities (points) and the country names matching their codes
communities = gpd.read_file(COMMUNITIES_URL)
country_names = pd.read_csv(COUNTRY_NAMES_URL)


# ---- 2. Count communities per country ----

n_comms = (communities.groupby('country')
                      .size()
                      .reset_index(name='n_communities'))

# Add country names so we can join with the polygons
n_comms = pd.merge(n_comms, country_names, how='left', on='country')

# Match the name Natural Earth uses for the Aland Islands
n_comms['admin'] = n_comms['admin'].replace('Aland Islands', 'Aland')


# ---- 3. Join counts to country polygons and reproject ----

arctic_countries = countries.merge(n_comms, how='inner', on='admin')
arctic_countries = arctic_countries.to_crs('epsg:3413')

# Reproject communities to match the countries
communities = communities.to_crs(arctic_countries.crs)


# ---- 4. Keep only the region at or above LAT_CUTOFF ----

# In EPSG:3413 the parallel at LAT_CUTOFF is a circle around the North Pole.
# Its radius is the distance from the pole to any point on that parallel.
pole = gpd.GeoSeries([Point(0, 90)], crs='epsg:4326').to_crs('epsg:3413')
edge = gpd.GeoSeries([Point(0, LAT_CUTOFF)], crs='epsg:4326').to_crs('epsg:3413')
radius = edge.distance(pole)[0]

# Circle covering the region at or above LAT_CUTOFF
mask = gpd.GeoDataFrame(geometry=pole.buffer(radius, resolution=64))

arctic_clipped = gpd.clip(arctic_countries, mask)


# ---- 5. Make the map ----

fig, ax = plt.subplots(figsize=(9, 8))

# Remove the axis for a cleaner map
ax.axis('off')

# Ocean background
mask.plot(ax=ax, color='#dde8f0')

# Countries colored by number of communities, in classes
arctic_clipped.plot(ax=ax,
                    column='n_communities',
                    cmap=CMAP,
                    scheme='UserDefined',
                    classification_kwds={'bins': [10, 50, 100, 200, 800]},
                    edgecolor='white',
                    linewidth=0.4,
                    legend=True,
                    legend_kwds={'title': 'Number of\ncommunities',
                                 'labels': ['1 to 10', '11 to 50', '51 to 100',
                                            '101 to 200', 'more than 200'],
                                 'loc': 'upper left',
                                 'bbox_to_anchor': (1, 0.95),
                                 'frameon': False}
                    )

# Communities as points
communities.plot(ax=ax, color='#e6550d', markersize=1, alpha=0.7)

# Outline of the region
mask.boundary.plot(ax=ax, color='0.5', linewidth=0.6)

ax.set_title(f'Arctic communities at or above {LAT_CUTOFF}°N, 2022',
             fontsize=14, weight='bold')

# Caption below the map
ax.annotate('Communities with at least 10,000 people (500 in Alaska), shown as orange points.\n'
            'Sources: Alaska Native Tribal Health Consortium; Natural Earth',
            xy=(0.5, -0.03), xycoords='axes fraction',
            ha='center', fontsize=8, color='0.35')


# ---- 6. Save the map ----

fig.savefig(OUTPUT_FILE, dpi=200, bbox_inches='tight')
print(f'Map saved to {OUTPUT_FILE}')
