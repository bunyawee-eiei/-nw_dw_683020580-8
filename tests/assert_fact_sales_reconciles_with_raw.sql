with raw_total as (
    select sum(quantity * unit_price * (1 - discount)) as net_amount
    from {{ source('raw', 'order_details') }}

    union all

    select sum(quantity * unit_price * (1 - discount)) as net_amount
    from {{ source('legacy', 'order_details') }}
),

reconciliation as (
    select
        sum(net_amount) as raw_net_amount,
        (select sum(net_amount) from {{ ref('fact_sales') }}) as fact_net_amount
    from raw_total
)

select
    raw_net_amount,
    fact_net_amount,
    abs(raw_net_amount - fact_net_amount) as difference
from reconciliation
where abs(raw_net_amount - fact_net_amount) > 0.01
