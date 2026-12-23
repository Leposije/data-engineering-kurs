SELECT d.delivery_id,
       to_date(d.pickup_datetime) AS datum_key,
       d.courier_id AS sluzba_key,
       d.pickup_location_id AS pickup_zona_key,
       d.dropoff_location_id AS dropoff_zona_key,
       d.payment_type,
       d.package_count,
       d.delivery_fee,
       d.delivery_distance,
       CAST(d.order_value AS DOUBLE) AS order_value,
       d.trajanje_min,
       CASE WHEN d.trajanje_min > k.obecano_vreme_min THEN 1 ELSE 0 END AS kasni

--FROM workspace.dbt_alepovic.refined_dostave as d
--LEFT JOIN workspace.dbt_alepovic.refined_kurirske_sluzbe k ON d.courier_id = k.courier_id
FROM {{ ref('refined_dostave') }} d
LEFT JOIN {{ ref('refined_kurirske_sluzbe') }} k ON d.courier_id = k.courier_id
