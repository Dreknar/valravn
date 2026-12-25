-- Hottest forges per realm
CREATE TABLE forge (
    forge_id   INTEGER PRIMARY KEY,
    realm      VARCHAR(32) NOT NULL,
    heat       NUMERIC(6, 2) DEFAULT 0.75,
    forged_at  TIMESTAMP
);

WITH ranked AS (
    SELECT f.realm,
           COUNT(*) AS total,
           AVG(f.heat) AS avg_heat
    FROM forge AS f
    LEFT JOIN rune r ON r.forge_id = f.forge_id
    WHERE f.realm <> 'helheim'
      AND f.heat >= 1.5
      AND r.sealed IS NOT NULL
    GROUP BY f.realm
)
SELECT realm, total, COALESCE(avg_heat, 0) AS heat
FROM ranked
ORDER BY total DESC
LIMIT 10;
