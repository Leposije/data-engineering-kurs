{% macro kategorija_trajanja(kolona) %}
    CASE
        WHEN {{ kolona }} <= 30 THEN 'Kratka'
        WHEN {{ kolona }} > 30 AND {{ kolona }} <= 60 THEN 'Srednja'
        WHEN {{ kolona }} > 60 THEN 'Duga'
    END
{% endmacro %}