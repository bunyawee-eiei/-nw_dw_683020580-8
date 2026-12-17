select
    f.source_system,
    f.order_id,
    f.product_key,
    d.full_date as order_date,
    f.shipped_date
from {{ ref('fact_sales') }} f
join {{ ref('dim_date') }} d
    on f.order_date_key = d.date_key
where f.shipped_date is not null
  and f.shipped_date < d.full_date
