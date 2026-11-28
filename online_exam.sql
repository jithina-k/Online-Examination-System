create database online_exam;
use online_exam;


CREATE TABLE students (
    student_id INT PRIMARY KEY AUTO_INCREMENT,
    name VARCHAR(100),
    email VARCHAR(100) UNIQUE,
    password VARCHAR(100)
);
insert into  students values(2,"Aswin","aswin@gmail.com","12345");
CREATE TABLE exams (
    exam_id INT PRIMARY KEY AUTO_INCREMENT,
    exam_name VARCHAR(100),
    duration INT
);

CREATE TABLE questions (
    question_id INT PRIMARY KEY AUTO_INCREMENT,
    exam_id INT,
    question VARCHAR(255),
    option_a VARCHAR(100),
    option_b VARCHAR(100),
    option_c VARCHAR(100),
    option_d VARCHAR(100),
    correct_answer VARCHAR(1),
    FOREIGN KEY (exam_id) REFERENCES exams(exam_id)
);

CREATE TABLE results (
    result_id INT PRIMARY KEY AUTO_INCREMENT,
    student_id INT,
    exam_id INT,
    score INT,
    percentage FLOAT,
    FOREIGN KEY (student_id) REFERENCES students(student_id),
    FOREIGN KEY (exam_id) REFERENCES exams(exam_id)
);

select * from students;
select * from exams;
select * from questions;
select * from results;


INSERT INTO exams (exam_name, duration)
VALUES
("Python Basics", 30),
("SQL Basics", 20),
("OOP in Python", 25);


INSERT INTO questions
(exam_id, question, option_a, option_b, option_c, option_d, correct_answer)
VALUES
(1, 'Which keyword is used to define a function in Python?',
 'func', 'def', 'function', 'define', 'B'),

(1, 'Which data type is used to store multiple values?',
 'int', 'float', 'list', 'bool', 'C'),

(1, 'Which symbol is used for comments in Python?',
 '//', '#', '/*', '--', 'B');

