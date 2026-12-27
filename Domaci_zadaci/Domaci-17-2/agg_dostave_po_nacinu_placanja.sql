{{ config(materialized='view') }}

SELECT payment_type,
       count(*) AS broj_dostava,
       round(sum(order_value), 2) AS ukupna_vrednost,
       round(avg(order_value), 2) AS prosecna_vrednost_dostave,
       round(100.0 * count(*) / sum(count(*)) OVER (), 2) AS procenat_u_ukupnom_broju
FROM {{ ref('fact_dostave') }}
GROUP BY payment_type