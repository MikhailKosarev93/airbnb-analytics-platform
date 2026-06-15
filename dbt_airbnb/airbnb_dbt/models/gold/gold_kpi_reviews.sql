select
    sentiment,
    count(*) as nb_reviews
from {{ ref('silver_reviews') }}
group by sentiment
