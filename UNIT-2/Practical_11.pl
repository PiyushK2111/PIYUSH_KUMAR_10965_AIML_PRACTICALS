% Name: Piyush Kumar, ERP: 10965

% Available colors
color(red).
color(green).
color(blue).

% Map regions
region(australia).
region(west).
region(north).
region(south).
region(east).

% Adjacent regions
adjacent(west, north).
adjacent(west, south).
adjacent(north, south).
adjacent(north, east).
adjacent(south, east).

% Check whether two adjacent regions
% have different colors
different(X, Y) :-
    X \= Y.

% Assign colors using backtracking
solve(W, N, S, E, A) :-

    color(W),
    color(N),
    color(S),
    color(E),
    color(A),

    different(W, N),
    different(W, S),
    different(N, S),
    different(N, E),
    different(S, E).

% Display solution
main :-
    solve(W, N, S, E, A),
    write('West: '), write(W), nl,
    write('North: '), write(N), nl,
    write('South: '), write(S), nl,
    write('East: '), write(E), nl,
    write('Australia: '), write(A), nl.
