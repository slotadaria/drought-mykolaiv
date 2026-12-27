import cdsapi

c = cdsapi.Client()

# Прямокутник довкола Миколаївської області: [Північ, Захід, Південь, Схід]
AREA = [48.5, 29.8, 46.0, 33.5]
VARIABLES = [
    "total_precipitation",          # опади
    "2m_temperature",               # температура (для випаровування)
    "potential_evaporation",        # готове потенційне випаровування (для порівняння)
    "volumetric_soil_water_layer_1" # вологість ґрунту 0-7 см (для перевірки)
]

def request(years, months, filename):
    c.retrieve(
        "reanalysis-era5-land-monthly-means",
        {
            "product_type": ["monthly_averaged_reanalysis"],
            "variable": VARIABLES,
            "year": [str(y) for y in years],
            "month": [f"{m:02d}" for m in months],
            "time": ["00:00"],
            "area": AREA,
            "data_format": "netcdf",
            "download_format": "unarchived",
        },
        filename,
    )

# 1991-2025: усі місяці
request(range(1991, 2026), range(1, 13), "era5land_mykolaiv_1991_2025.nc")
# 2026: січень-вересень (весь вегетаційний сезон останнього року)
request([2026], range(1, 10), "era5land_mykolaiv_2026.nc")

print("Готово!")
