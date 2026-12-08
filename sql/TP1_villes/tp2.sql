# 1
SELECT ville_nom, ville_population_2012
FROM villes_france_free
ORDER BY ville_population_2012 DESC
LIMIT 10

# 2
SELECT ville_nom, ville_surface
FROM villes_france_free
ORDER BY ville_surface ASC
LIMIT 50

# 3
SELECT departement_nom
FROM departement
WHERE departement_code >= 97

# 4
SELECT ville_nom, departement_nom, ville_population_2012
FROM villes_france_free
JOIN departement ON ville_departement = departement_code
ORDER BY ville_population_2012 DESC
LIMIT 10

# 5
SELECT d.departement_nom, d.departement_code, COUNT(v.ville_id) AS nb_communes
FROM departement AS d
LEFT JOIN villes_france_free AS v ON d.departement_code = v.ville_departement
GROUP BY d.departement_code, d.departement_nom
ORDER BY nb_communes DESC

# 6
SELECT d.departement_nom, SUM(v.ville_surface) AS superficie
FROM departement AS d
LEFT JOIN villes_france_free AS v ON d.departement_code = v.ville_departement
GROUP BY d. departement_nom
ORDER BY superficie DESC
LIMIT 10

# 7
SELECT ville_nom
FROM villes_france_free
WHERE ville_nom LIKE 'Saint%'

# 8
SELECT ville_nom, COUNT(*) AS nb_occurence
FROM villes_france_free
GROUP BY ville_nom
HAVING COUNT(*) > 1
ORDER BY nb_occurence DESC

# 9
SELECT ville_nom, ville_surface
FROM villes_france_free
WHERE ville_surface > (SELECT AVG(ville_surface) FROM villes_france_free)

# 10
SELECT d.departement_nom, SUM(v.ville_population_2012) AS population_totale
FROM departement AS d
JOIN villes_france_free AS v ON d.departement_code = v.ville_departement
GROUP BY d.departement_nom
HAVING SUM(v.ville_population_2012) > 2000000

# 11 
UPDATE villes_france_free
SET ville_nom = REPLACE(ville_nom, '-', ' ')
WHERE ville_nom LIKE 'SAINT-%';

SELECT ville_nom
FROM villes_france_free
WHERE ville_nom LIKE 'SAINT%'