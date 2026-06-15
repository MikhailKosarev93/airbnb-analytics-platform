select
    is_full_moon,
    sentiment,
    count(*) as nb_reviews
from {{ ref('silver_reviews_enriched') }}
group by is_full_moon, sentiment
order by is_full_moon, sentiment
