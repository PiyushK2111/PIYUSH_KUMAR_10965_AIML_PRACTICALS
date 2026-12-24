% Name: Piyush Kumar, ERP: 10965

% Experiment 7: Greedy Best-First Search

% Graph Facts
edge(a, b).
edge(a, c).
edge(b, d).
edge(b, e).
edge(c, f).
edge(d, g).
edge(e, g).
edge(f, g).

% Heuristic Values (Estimated Distance to Goal G)
heuristic(a, 7).
heuristic(b, 6).
heuristic(c, 4).
heuristic(d, 3).
heuristic(e, 2).
heuristic(f, 1).
heuristic(g, 0).

% Undirected Graph
connected(X, Y) :- edge(X, Y).
connected(X, Y) :- edge(Y, X).

% Greedy Best-First Search
greedy(Start, Goal, Path) :-
    gbfs([[Start]], Goal, RevPath),
    reverse(RevPath, Path).

% Base Case
gbfs([[Goal|Rest]|_], Goal, [Goal|Rest]).

% Recursive Case
gbfs([Current|Queue], Goal, Path) :-
    Current = [Node|_],
    findall(H-[Next|Current],
        (connected(Node, Next),
         \+ member(Next, Current),
         heuristic(Next, H)),
        Neighbors),
    sort(Neighbors, Sorted),
    extract_paths(Sorted, NewPaths),
    append(Queue, NewPaths, UpdatedQueue),
    gbfs(UpdatedQueue, Goal, Path).

% Extract paths from sorted heuristic values
extract_paths([], []).

extract_paths([_-Path|T], [Path|R]) :-
    extract_paths(T, R).

% Goal
:- initialization(main).

main :-
    greedy(a, g, Path),
    write('Greedy Best-First Search Path: '),
    write(Path),
    nl,
    halt.
