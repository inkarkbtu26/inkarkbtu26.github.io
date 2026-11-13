DROP TABLE if EXISTS employees;
drop TABLE if EXISTS departments;

CREATE TABLE departments (
    id INTEGER PRIMARY KEY,
    name TEXT NOT NULL UNIQUE,
    floor INTEGER
) STRICT;

CREATE TABLE employees(
    id INTEGER PRIMARY KEY,
    name TEXT NOT NULL,
    position TEXT NOT NULL,
    salary INTEGER,
    hired TEXT,
    department_id INTEGER REFERENCES departments(id)
) STRICT;

INSERT INTO departments (name, floor)
 VALUES ('Корпоративное право', 3),
('Судебный отдел', 5),
('Налоговое право', 2),
('Интеллектуальная собственность', 4);

INSERT INTO employees (name, position, salary, hired, department_id) VALUES
('Айгуль Серикова', 'Старший юрист', 450000, '2022-03-15', 1),
('Ерлан Нурланов', 'Юрист', 320000, '2023-07-01', 1),
('Камила Ахметова', 'Помощник юриста', 220000, '2024-01-20', 1),
('Данияр Оспанов', 'Руководитель отдела', 580000, '2020-11-10', 2),
('Сауле Жумабекова', 'Юрист', 350000, '2023-02-14', 2),
('Тимур Касымов', 'Стажёр', 150000, '2024-09-01', 2),
('Алина Бекмуратова', 'Старший юрист', 470000, '2021-05-22', 3),
('Нурсултан Иманов', 'Юрист', 310000, '2023-11-03', 3),
('Жанна Тлеугалиева', 'Помощник юриста', 210000, '2024-04-18', 4),
('Арман Сулейменов', 'Юрист', 340000, '2022-08-30', 4);

UPDATE employees
SET salary = salary + 50000
WHERE name = 'Ерлан Нурланов';

DELETE FROM employees
WHERE name = 'Тимур Касымов';