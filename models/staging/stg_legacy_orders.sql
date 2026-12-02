select
    'legacy'                                                as source_system,
    id                                                       as order_id,
    employee_id,
    customer_id,
    order_date,
    shipped_date,
    shipper_id,
    shipping_fee,
    payment_type,
    paid_date,
    status_id                                                as order_status_id
from {{ source('raw', 'legacy_orders') }}