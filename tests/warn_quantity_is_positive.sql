{{ config(severity='warn') }}

select
    source_system,
    order_id,
    product_key,
    quantity
from {{ ref('fact_sales') }}
where quantity is null
   or quantity <= 0
