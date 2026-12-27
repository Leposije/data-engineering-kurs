{% set zone = [1, 2, 3] %}

SELECT s.naziv,
       count(*) AS ukupno_dostava,
       round(sum(f.delivery_fee), 2) AS ukupno_naplaceno,
{% for zona in zone %}
       sum(CASE WHEN f.pickup_zona_key = {{ zona }} THEN 1 ELSE 0 END) AS zona_{{ zona }}{{ "," if not loop.last }}
{% endfor %}
FROM {{ ref('fact_dostave') }} f
JOIN {{ ref('dim_kurirska_sluzba') }} s ON f.sluzba_key = s.sluzba_key
GROUP BY s.naziv