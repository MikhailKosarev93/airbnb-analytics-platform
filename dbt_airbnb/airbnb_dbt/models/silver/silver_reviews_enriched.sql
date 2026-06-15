select
    r.listing_id,
    r.review_date,
    r.reviewer_name,
    r.comments,
    r.sentiment,
    l.room_type,
    l.price,
    l.host_id,
    h.host_name,
    h.host_is_superhost,
    case
        when date(r.review_date) = date(f.full_moon_date) then 1
        else 0
    end as is_full_moon
from {{ ref('silver_reviews') }} r
left join {{ ref('silver_listings') }} l
    on r.listing_id = l.listing_id
left join {{ ref('silver_hosts') }} h
    on l.host_id = h.host_id
left join {{ ref('silver_full_moon_dates') }} f
    on date(r.review_date) = date(f.full_moon_date)
