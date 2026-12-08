# 1
SELECT *
FROM client
WHERE prenom = 'Muriel' AND password = SHA1('test11')

# 2
SELECT cl.nom, COUNT(cl.commande_id) AS nb_fois_commande
FROM commande_ligne AS cl
JOIN commande AS co ON cl.commande_id = co.id
GROUP BY cl.nom
HAVING COUNT(cl.commande_id) > 1

# 3 TODO, pas réussi
SELECT cl.nom, co.id
FROM commande_ligne AS cl
JOIN commande AS co ON cl.commande_id = co.id
GROUP BY cl.nom, 
HAVING COUNT(cl.commande_id) > 1

# 4
UPDATE commande_ligne
SET prix_total = (prix_unitaire * quantite)

# 5
SELECT co.id, co.date_achat, SUM(cl.prix_total), cu.prenom, cu.nom
FROM commande AS co
JOIN commande_ligne AS cl ON co.id = cl.commande_id
JOIN client AS cu ON co.client_id = cu.id
GROUP BY co.id

# 6
UPDATE commande as co
SET cache_prix_total = (
    SELECT SUM(cl.prix_total)
    FROM commande_ligne AS cl
    WHERE cl.commande_id = co.id)

# 7
SELECT DATE_FORMAT(date_achat, '%Y-%m') AS mois, SUM(cache_prix_total) AS montant_global
FROM commande
GROUP BY DATE_FORMAT(date_achat, '%Y-%m')
ORDER BY mois;

# 8
SELECT cu.nom, cu.prenom, SUM(co.cache_prix_total) AS montant_total
FROM client AS cu
JOIN commande AS co ON cu.id = co.client_id
GROUP BY cu.nom, cu.prenom
ORDER BY SUM(co.cache_prix_total) DESC
LIMIT 10

# 9
SELECT co.date_achat, SUM(co.cache_prix_total) AS montant_total
FROM commande AS co
GROUP BY co.date_achat
ORDER BY co.date_achat ASC

# 10
ALTER TABLE commande
ADD COLUMN category INT

SELECT *
FROM commande

# 11
UPDATE commande
SET category = 
    CASE 
        WHEN cache_prix_total < 200 THEN 1
        WHEN cache_prix_total <= 500 THEN 2
        WHEN cache_prix_total <= 1000 THEN 3
        ELSE  4
    END

# 12
CREATE TABLE command_category(
    id INT PRIMARY KEY,
    description VARCHAR(50) NOT NULL
)

# 13
INSERT INTO command_category (id, description) VALUES
    (1, "commandes de moins de 200€"),
    (2, "commandes entre 200€ et 500€"),
    (3, "commandes entre 500€ et 1000€"),
    (4, "commandes de plus de 1000€")

SELECT *
FROM commande

# 14
DELETE FROM commande_ligne
WHERE commande_id IN (
    SELECT id
    FROM commande
    WHERE date_achat < '2019-02-01'
);

DELETE FROM commande
WHERE date_achat < '2019-02-01';

SELECT *
FROM commande_ligne