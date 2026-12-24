% Name: Piyush Kumar, ERP: 10965

% Experiment 12: N-Queens using Backtracking

% Check whether a position is safe
safe(_, []).
safe(Row/Col, [R/C | Rest]) :-
    Row =\= R,
    abs(Row - R) =\= abs(Col - C),
    safe(Row/Col, Rest).

% Generate N queens positions
queens(N, Solution) :-
    numlist(1, N, Columns),
    place_queens(Columns, [], Solution).

% Place queens using backtracking
place_queens([], Queens, Queens).

place_queens([Col | Rest], Placed, Solution) :-
    between(1, 8, Row),
    safe(Row/Col, Placed),
    place_queens(Rest, [Row/Col | Placed], Solution).

% Display solution
main :-
    queens(8, Solution),
    write('N-Queens Solution:'),
    nl,
    write(Solution),
    nl.
