select
    cast(id as integer) as host_id,
    cast(name as varchar) as host_name,
    case
        when is_superhost = 't' then true
        else false
    end as host_is_superhost,
    cast(created_at as timestamp) as created_at,
    cast(updated_at as timestamp) as updated_at
from {{ ref('bronze_hosts') }}
