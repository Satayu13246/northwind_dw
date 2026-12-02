select distinct
    'current'                                                as source_system,
    id                                                       as order_id,
    employee_id,
    customer_id,
    cast(strptime(order_date,   '%m/%d/%Y %H:%M:%S') as date)         as order_date,
    cast(strptime(shipped_date, '%m/%d/%Y %H:%M:%S') as date)         as shipped_date,
    shipper_id,
    shipping_fee,
    payment_type,
    cast(strptime(paid_date,    '%m/%d/%Y %H:%M:%S') as date)         as paid_date,
    status_id                                                as order_status_id
from {{ source('raw', 'orders') }}