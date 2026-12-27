{{ config(
    materialized='incremental',
    incremental_strategy='merge',
    unique_key=['mesec_key', 'zona_key']
) }}

SELECT date_format(datum_key, 'yyyy-MM') AS mesec_key,
       pickup_zona_key AS zona_key,
       count(*) AS broj_dostava,
       round(sum(delivery_distance), 2) AS ukupna_udaljenost_km,
       round(avg(delivery_distance), 2) AS prosecna_udaljenost_km
FROM {{ ref('fact_dostave') }}
{% if is_incremental() %}
WHERE date_format(datum_key, 'yyyy-MM') >= (SELECT max(mesec_key) FROM {{ this }})
{% endif %}
GROUP BY date_format(datum_key, 'yyyy-MM'), pickup_zona_key