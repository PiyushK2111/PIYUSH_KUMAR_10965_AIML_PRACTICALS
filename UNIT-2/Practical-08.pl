% Name: Piyush Kumar, ERP: 10965

% Experiment 8: A* Search Algorithm

% Graph Facts with Edge Costs
edge(a, b, 2).
edge(a, c, 4).
edge(b, d, 5).
edge(b, e, 2).
edge(c, f, 3).
edge(d, g, 3).
edge(e, g, 4).
edge(f, g, 2).

% Heuristic Values (Estimated Cost to Goal)
heuristic(a, 7).
heuristic(b, 6).
heuristic(c, 4).
heuristic(d, 3).
heuristic(e, 2).
heuristic(f, 1).
heuristic(g, 0).

% Undirected Graph
connected(X, Y, C) :- edge(X, Y, C).
connected(X, Y, C) :- edge(Y, X, C).

% A* Search
astar(Start, Goal, Path, Cost) :-
    heuristic(Start, H),
    astar_search([[H, 0, [Start]]], Goal, RevPath, Cost),
    reverse(RevPath, Path).

% Goal Found
astar_search([[_, Cost, [Goal|Rest]]|_], Goal,
             [Goal|Rest], Cost).

% Recursive Search
astar_search([[_, G, [Node|Rest]]|Queue],
             Goal, Path, Cost) :-

    findall([F, NewG, [Next,Node|Rest]],
        (connected(Node, Next, C),
         \+ member(Next, [Node|Rest]),
         NewG is G + C,
         heuristic(Next, H),
         F is NewG + H),
        NewPaths),

    append(Queue, NewPaths, UpdatedQueue),
    sort(UpdatedQueue, SortedQueue),

    astar_search(SortedQueue, Goal, Path, Cost).

% Goal
:- initialization(main).

main :-
    astar(a, g, Path, Cost),
    write('Optimal Path: '),
    write(Path), nl,
    write('Total Cost: '),
    write(Cost), nl,
    halt.
