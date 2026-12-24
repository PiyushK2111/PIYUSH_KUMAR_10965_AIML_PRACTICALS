% Name: Piyush Kumar, ERP: 10965

% Experiment 1: Student-Course Database

% Domains
domains
    student = symbol
    course = symbol

% Predicates
predicates
    enrolled(student, course)
    student_exists(student)

% Clauses (Facts)
clauses
    enrolled(piyush, java).
    enrolled(rahul, python).
    enrolled(amit, dsa).
    enrolled(piyush, python).

    student_exists(piyush).
    student_exists(rahul).
    student_exists(amit).

% Goals
goal
    enrolled(piyush, java).
