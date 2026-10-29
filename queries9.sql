SELECT cases.number, cases.client, lawyers.name
FROM cases JOIN lawyers on cases.lawyer_id = lawyers.id

SELECT cases.number, lawyers.name from cases JOIN lawyers on cases.lawyer_id = lawyer_id
where lawyers.name = "Мария Ким"


SELECT cases.number, lawyers.name from cases JOIN lawyers on cases.lawyer_id = lawyer_id
where cases.status = "в работе" ORDER by lawyers.name

SELECT count(*) from cases
where status = "в работе"

SELECT sum(amount)
FROM cases
where client = "ТОО Альфа"

SELECT avg(amount)
from cases

SELECT max(amount) , min(amount)
from cases 

SELECT  court, sum(amount) from cases GROUP by court order by sum(amount) DESC