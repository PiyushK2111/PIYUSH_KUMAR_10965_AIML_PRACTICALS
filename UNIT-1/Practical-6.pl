% Name: Piyush Kumar, ERP: 10965

% Experiment 6: BFS Shortest Path

% Graph Facts (Undirected Graph)
edge(a, b).
edge(a, c).
edge(b, d).
edge(b, e).
edge(c, f).
edge(d, g).
edge(e, g).
edge(f, g).

% Find connected nodes
connected(X, Y) :- edge(X, Y).
connected(X, Y) :- edge(Y, X).

% BFS Algorithm
bfs(Start, Goal, Path) :-
    bfs_queue([[Start]], Goal, RevPath),
    reverse(RevPath, Path).

% Base Case
bfs_queue([[Goal|Rest]|_], Goal, [Goal|Rest]).

% Recursive Case
bfs_queue([Current|Queue], Goal, Path) :-
    Current = [Node|_],
    findall([Next|Current],
        (connected(Node, Next),
         \+ member(Next, Current)),
        NewPaths),
    append(Queue, NewPaths, UpdatedQueue),
    bfs_queue(UpdatedQueue, Goal, Path).

% Goal
:- initialization(main).

main :-
    bfs(a, g, Path),
    write('Shortest Path: '),
    write(Path),
    nl,
    halt.
