SELECT c.condition_name, c.description
FROM conditions c
JOIN contract_types t ON c.contract_type_id = t.id
WHERE t.name = 'Купля-продажа' AND c.is_essential = 1;

SELECT t.name AS contract_type, c.condition_name, c.is_essential
FROM conditions c
JOIN contract_types t ON c.contract_type_id = t.id
ORDER BY t.name, c.condition_name;

SELECT t.name, COUNT(c.id) AS conditions_count
FROM contract_types t
LEFT JOIN conditions c ON t.id = c.contract_type_id
GROUP BY t.id, t.name
ORDER BY conditions_count DESC;

SELECT 
    CASE WHEN is_essential = 1 THEN 'Существенные' ELSE 'Несущественные' END AS type,
    COUNT(*) AS count
FROM conditions
GROUP BY is_essential;

SELECT 
    t.name AS contract_type,
    t.gk_article,
    c.condition_name,
    CASE WHEN c.is_essential = 1 THEN 'Да' ELSE 'Нет' END AS essential
FROM contract_types t
JOIN conditions c ON t.id = c.contract_type_id
ORDER BY t.name, c.is_essential DESC;