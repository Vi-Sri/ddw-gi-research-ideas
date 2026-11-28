# Datasets: Did GI clinicians switch IV iron after the FCM vs FDI hypophosphatemia trial?

CMS Medicare Physician & Other Practitioners by Provider and Service (public), filtered to Gastroenterology specialty; HCPCS list for IV iron products (**verify** codes).

Shared access notes (credentialing, DUAs, caveats) are in [../../datasets.md](../../datasets.md).

## Get the data
- CMS Part B dataset page: https://data.cms.gov/provider-summary-by-type-of-service/medicare-physician-other-practitioners/medicare-physician-other-practitioners-by-provider-and-service
- 2024 CSV: https://data.cms.gov/sites/default/files/2026-05/b5ebab5a-f490-418a-9bce-4b9f31419356/PHY_R26_P05_V10_D24_Prov_Svc.csv
- Script: code/data_access/download_public.sh cms
- Latest year listed on 27 Nov 2026 is 2024
- Drive copy (extract of IV iron HCPCS rows only: J1439, J1437, J1756, J1750, J2916, Q0138; the full 3.25 GB CSV is over Drive's 25 MB upload cap; private to the owner): https://drive.google.com/drive/folders/13_5rDZ18PUKhc9NMr17Mz7vXuMBNnWjI
- Full access steps, waits and fallbacks: [docs/data-access/README.md](../../docs/data-access/README.md)
