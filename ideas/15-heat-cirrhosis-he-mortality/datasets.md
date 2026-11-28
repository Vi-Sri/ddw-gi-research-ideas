# Datasets: Extreme-heat months and deaths from cirrhosis and HE

CDC WONDER multiple cause of death; NOAA nClimDiv or PRISM/ERA5 county temperature. NVSS restricted-use for county-month.

Shared access notes (credentialing, DUAs, caveats) are in [../../datasets.md](../../datasets.md).

## Get the data
- CDC WONDER MCD: https://wonder.cdc.gov/mcd.html
- NOAA nClimDiv: https://www.ncei.noaa.gov/monitoring-content/data/us/climdiv/monthly/current/
- PRISM: https://prism.oregonstate.edu/
- ERA5: https://cds.climate.copernicus.eu/datasets/reanalysis-era5-single-levels
- Script: code/data_access/download_public.sh climdiv
- Drive copy (gzipped nClimDiv county temperature, 20261105 file; private to the owner): https://drive.google.com/drive/folders/1pbFWlOaOfKC2gVFqzBnj6J-kj-GE4klO
- Full access steps, waits and fallbacks: [docs/data-access/README.md](../../docs/data-access/README.md)
