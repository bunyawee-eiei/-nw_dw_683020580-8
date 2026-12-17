select
    source_system,
    order_id,
    product_key,
    net_amount
from {{ ref('fact_sales') }}
where net_amount is null
   or net_amount < 0
