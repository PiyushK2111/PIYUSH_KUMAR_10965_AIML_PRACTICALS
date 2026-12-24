% Name: Piyush Kumar, ERP: 10965

% Experiment 2: Arithmetic Operations, Factorial and Fibonacci

% Domains
domains
    number = integer

% Predicates
predicates
    arithmetic(number, number)
    factorial(number, number)
    fibonacci(number, number)
    fib_series(number, number, number)

% Clauses
clauses

    % Basic Arithmetic Operations
    arithmetic(A, B) :-
        Sum = A + B,
        Diff = A - B,
        Product = A * B,
        write("Addition: "), write(Sum), nl,
        write("Subtraction: "), write(Diff), nl,
        write("Multiplication: "), write(Product), nl,
        write("Division: "), write(A / B), nl.

    % Factorial using Recursion
    factorial(0, 1).

    factorial(N, F) :-
        N > 0,
        N1 = N - 1,
        factorial(N1, F1),
        F = N * F1.

    % Fibonacci using Recursion
    fibonacci(0, 0).
    fibonacci(1, 1).

    fibonacci(N, F) :-
        N > 1,
        N1 = N - 1,
        N2 = N - 2,
        fibonacci(N1, F1),
        fibonacci(N2, F2),
        F = F1 + F2.

% Goal
goal
    arithmetic(10, 5).
