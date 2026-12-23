SELECT location_id AS zona_key, zone, region
--FROM workspace.dbt_alepovic.refined_zone_dostave
FROM {{ ref('refined_zone_dostave') }}
