% Name: Piyush Kumar, ERP: 10965

% Experiment 9: Hill Climbing Algorithm

% Objective Function
value(X, Y) :-
    Y is -((X - 5) * (X - 5)) + 25.

% Generate neighboring solutions
neighbor(X, N) :-
    N is X + 1.
neighbor(X, N) :-
    N is X - 1.

% Hill Climbing Algorithm
hill_climb(X, BestX, BestY) :-
    value(X, Y),
    findall(V-N,
        (neighbor(X, N),
         value(N, V),
         V > Y),
        Neighbors),
    (Neighbors = [] ->
        BestX = X,
        BestY = Y
    ;
        sort(Neighbors, Sorted),
        last(Sorted, _-NextX),
        hill_climb(NextX, BestX, BestY)
    ).

% Goal
:- initialization(main).

main :-
    hill_climb(0, X, Y),
    write('Optimal X: '), write(X), nl,
    write('Maximum Value: '), write(Y), nl,
    halt.
