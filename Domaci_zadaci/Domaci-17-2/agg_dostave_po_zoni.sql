{% set samo_skupi_paketi = true %}

SELECT pickup_zona_key AS zona_key,
       count(*) AS broj_dostava,
       round(avg(order_value), 2) AS prosecna_vrednost_dostave,
       round(avg(trajanje_min), 1) AS prosecno_trajanje_min
FROM {{ ref('fact_dostave') }}
{% if samo_skupi_paketi %}
WHERE order_value > 1000
{% endif %}
GROUP BY pickup_zona_key