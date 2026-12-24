% Name: Piyush Kumar, ERP: 10965

% Experiment 3: List Manipulation

% Domains
domains
    mylist = integer*

% Predicates
predicates
    append_list(mylist, mylist, mylist)
    reverse_list(mylist, mylist)
    member_search(integer, mylist)
    list_length(mylist, integer)

% Clauses
clauses

    % Append two lists
    append_list([], L, L).

    append_list([H|T], L, [H|R]) :-
        append_list(T, L, R).

    % Reverse a list
    reverse_list([], []).

    reverse_list([H|T], R) :-
        reverse_list(T, R1),
        append_list(R1, [H], R).

    % Search an element in a list
    member_search(X, [X|_]).

    member_search(X, [_|T]) :-
        member_search(X, T).

    % Find length of a list
    list_length([], 0).

    list_length([_|T], N) :-
        list_length(T, N1),
        N = N1 + 1.

% Goal
goal
    append_list([1,2,3], [4,5], R),
    write("Appended List: "), write(R), nl,

    reverse_list([1,2,3,4], Rev),
    write("Reversed List: "), write(Rev), nl,

    member_search(3, [1,2,3,4]),
    write("Element Found"), nl,

    list_length([1,2,3,4,5], Len),
    write("Length: "), write(Len).
