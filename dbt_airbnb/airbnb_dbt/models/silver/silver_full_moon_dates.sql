select
    cast(full_moon_date as timestamp) as full_moon_date
from {{ ref('bronze_full_moon_dates') }}
