select
    'current'           as source_system,
    id                  as order_details_id,
    order_id,               
    product_id,                            
    quantity,                             
    unit_price,                         
    cast(discount as float)   as discount,                              
    status_id,                             
    cast(strptime(date_allocated,   '%m/%d/%Y %H:%M:%S') as date)         as date_allocated,                
    purchase_order_id,                       
    inventory_id
from {{source('raw', 'order_details')}}           