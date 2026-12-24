% Name: Piyush Kumar, ERP: 10965

% Experiment 10: Simulated Annealing

% Objective Function
value(X, Y) :-
    Y is X * sin(10 * pi * X) + 1.

% Generate a random neighboring solution
neighbor(X, N) :-
    random(R),
    N is max(0, min(1, X + (R - 0.5) * 0.2)).

% Calculate acceptance probability
acceptance(Current, Next, T, P) :-
    P is exp((Next - Current) / T).

% Simulated Annealing
anneal(X, T, BestX, BestY) :-
    value(X, Y),
    (T < 0.01 ->
        BestX = X,
        BestY = Y
    ;
        neighbor(X, N),
        value(N, NY),
        (NY > Y ->
            NextX = N
        ;
            acceptance(Y, NY, T, P),
            random(R),
            (R < P -> NextX = N ; NextX = X)
        ),
        NT is T * 0.95,
        anneal(NextX, NT, BestX, BestY)
    ).

% Goal
:- initialization(main).

main :-
    set_random(seed(42)),
    anneal(0.5, 1.0, X, Y),
    write('Simulated Annealing Result:'), nl,
    write('Best X: '), write(X), nl,
    write('Best Value: '), write(Y), nl,
    halt.
