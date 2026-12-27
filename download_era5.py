import cdsapi
c = cdsapi.Client()
c.retrieve(
    "reanalysis-era5-single-levels-monthly-means",
    {
        "product_type": ["monthly_averaged_reanalysis"],
        "variable": ["total_precipitation", "2m_temperature"],
        "year": [str(y) for y in range(1991, 2026)],
        "month": [f"{m:02d}" for m in range(1, 13)],
        "time": ["00:00"],
        "area": [48.5, 29.8, 46.0, 33.5],
        "data_format": "netcdf",
        "download_format": "unarchived",
    },
    "data/era5_mykolaiv_1991_2025.nc",
)
print("Готово!")
