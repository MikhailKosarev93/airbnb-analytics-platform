select
    cast(id as integer) as listing_id,
    cast(listing_url as varchar) as listing_url,
    cast(name as varchar) as listing_name,
    cast(room_type as varchar) as room_type,
    cast(minimum_nights as integer) as minimum_nights,
    cast(host_id as integer) as host_id,
    cast(replace(price, '$', '') as double) as price,
    cast(created_at as timestamp) as created_at,
    cast(updated_at as timestamp) as updated_at
from {{ ref('bronze_listings') }}
