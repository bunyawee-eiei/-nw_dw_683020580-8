-- Q2: ลูกค้า 5 อันดับแรกตามยอดขาย และอยู่เมืองใด
select
    c.company,
    c.city,
    count(distinct f.order_id) as orders,
    round(sum(f.net_amount), 2) as revenue
from main_warehouse.fact_sales f
join main_warehouse.dim_customer c
    on c.customer_key = f.customer_key
group by 1, 2
order by revenue desc
limit 5