select
    cast(listing_id as integer) as listing_id,
    cast(date as timestamp) as review_date,
    cast(reviewer_name as varchar) as reviewer_name,
    cast(comments as varchar) as comments,
    lower(trim(cast(sentiment as varchar))) as sentiment
from {{ ref('bronze_reviews') }}
