select
    room_type,
    count(*) as nb_listings,
    avg(price) as avg_price,
    avg(minimum_nights) as avg_minimum_nights
from {{ ref('silver_listings') }}
group by room_type
