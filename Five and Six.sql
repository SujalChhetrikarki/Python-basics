CREATE DATABASE School;

USE School;

CREATE TABLE Student (
    RollNo INT,
    Name VARCHAR(30),
    Class INT,
    Address VARCHAR(30),
    Marks INT
);

INSERT INTO Student VALUES
(1, 'Ram', 10, 'Lalitpur', 75),
(2, 'Sita', 10, 'Kathmandu', 82),
(3, 'Hari', 10, 'Bhaktapur', 65),
(4, 'Gita', 10, 'Patan', 55),
(5, 'Ramesh', 10, 'Kirtipur', 90);

SELECT * FROM Student;