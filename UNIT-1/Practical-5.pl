% Name: Piyush Kumar, ERP: 10965

% Experiment 5: Student Performance Analysis

% Domains
domains
    student = symbol
    marks = integer

% Predicates
predicates
    student_marks(student, marks)
    topper(student)
    average(student)
    fail(student)
    performance(student)

% Clauses
clauses

    % Student Marks (Facts)
    student_marks(piyush, 95).
    student_marks(rahul, 75).
    student_marks(amit, 45).
    student_marks(priya, 88).
    student_marks(kishlay, 30).

    % Classification Rules

    % Topper: Marks >= 85
    topper(S) :-
        student_marks(S, M),
        M >= 85.

    % Average: Marks between 50 and 84
    average(S) :-
        student_marks(S, M),
        M >= 50,
        M < 85.

    % Fail: Marks below 50
    fail(S) :-
        student_marks(S, M),
        M < 50.

    % Display Student Performance
    performance(S) :-
        topper(S),
        write(S), write(" is a Topper"), nl.

    performance(S) :-
        average(S),
        write(S), write(" is an Average Student"), nl.

    performance(S) :-
        fail(S),
        write(S), write(" has Failed"), nl.

% Goal
goal
    performance(piyush),
    performance(rahul),
    performance(amit),
    performance(priya),
    performance(kishlay).
