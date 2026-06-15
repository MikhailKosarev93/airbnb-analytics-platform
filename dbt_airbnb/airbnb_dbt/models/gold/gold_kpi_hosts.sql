select
    host_is_superhost,
    count(*) as nb_hosts
from {{ ref('silver_hosts') }}
group by host_is_superhost
