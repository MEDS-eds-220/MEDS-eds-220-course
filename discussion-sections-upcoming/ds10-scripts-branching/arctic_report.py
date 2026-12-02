"""
Summary report of Arctic communities.

Prints a short report about the Arctic communities dataset: how many
communities there are, which countries have the most communities, and
the largest community in one country.

How to run it from a terminal, inside the folder that contains this file:
    conda activate eds220-env
    python arctic_report.py
"""

import geopandas as gpd


# ---- Settings ----

# Two-letter code of the country to report on
COUNTRY = 'US'

# Number of countries to list in the ranking
TOP_N = 5

# Data source
COMMUNITIES_URL = 'https://cn.dataone.org/cn/v2/resolve/urn%3Auuid%3Aed7718ae-fb0d-43dd-9270-fbfe80bfc7a4'


# ---- 1. Load data ----

communities = gpd.read_file(COMMUNITIES_URL)

print('ARCTIC COMMUNITIES REPORT')
print()


# ---- 2. Overview ----

print('Total number of communities:', len(communities))
print('Total population:', communities['population'].sum())
print()


# ---- 3. Countries with the most communities ----

n_comms = communities.groupby('country').size().sort_values(ascending=False)

print(f'Top {TOP_N} countries by number of communities:')
print(n_comms.head(TOP_N))
print()


# ---- 4. Largest community in COUNTRY ----

country_comms = communities[communities['country'] == COUNTRY]
country_comms = country_comms.sort_values('population', ascending=False)
largest = country_comms.iloc[0]

print(f'Number of communities in {COUNTRY}:', len(country_comms))
print(f'Largest community in {COUNTRY}:', largest['name'])
print('Population:', largest['population'])
