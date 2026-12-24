% Name: Piyush Kumar, ERP: 10965

% Experiment 4: College Timetable Knowledge Base

% Domains
domains
    faculty = symbol
    subject = symbol
    classroom = symbol
    day = symbol
    time = symbol

% Predicates
predicates
    timetable(faculty, subject, classroom, day, time)
    faculty_subject(faculty, subject)
    subject_room(subject, classroom)
    faculty_schedule(faculty, day, time)

% Clauses
clauses

    % Timetable Facts
    timetable(amit, java, room101, monday, morning).
    timetable(rahul, python, room102, monday, afternoon).
    timetable(priya, dsa, room103, tuesday, morning).
    timetable(amit, python, room101, wednesday, morning).
    timetable(rahul, dsa, room102, thursday, afternoon).
    timetable(priya, java, room103, friday, morning).

    % Faculty teaching a subject
    faculty_subject(F, S) :-
        timetable(F, S, _, _, _).

    % Classroom assigned to a subject
    subject_room(S, R) :-
        timetable(_, S, R, _, _).

    % Faculty schedule on a particular day and time
    faculty_schedule(F, D, T) :-
        timetable(F, _, _, D, T).

% Goal
goal
    faculty_subject(amit, S),
    write("Amit teaches: "), write(S), nl.
