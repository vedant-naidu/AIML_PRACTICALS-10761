
% A* Search Algorithm in Prolog

% Graph edges with costs
edge(a, b, 2).
edge(a, c, 4).
edge(b, d, 3).
edge(b, e, 5).
edge(c, f, 2).
edge(c, g, 5).
edge(d, h, 4).
edge(e, h, 2).
edge(f, h, 3).
edge(g, h, 2).

% Heuristic values
heuristic(a, 7).
heuristic(b, 6).
heuristic(c, 4).
heuristic(d, 4).
heuristic(e, 2).
heuristic(f, 3).
heuristic(g, 2).
heuristic(h, 0).

% Main A* predicate
astar(Start, Goal, Path, Cost) :-
    heuristic(Start, H),
    search([[H, 0, [Start]]], Goal, RevPath, Cost),
    reverse(RevPath, Path).

% Goal condition
search([[_, Cost, [Goal|Rest]]|_],
       Goal, [Goal|Rest], Cost).

% Expand current node
search([[_, G, [Current|Rest]]|Queue],
       Goal, Path, Cost) :-

    findall([F, NewG, [Next,Current|Rest]],
        (edge(Current, Next, C),
         \+ member(Next, [Current|Rest]),
         NewG is G + C,
         heuristic(Next, H),
         F is NewG + H),
        Children),

    append(Queue, Children, NewQueue),
    sort(NewQueue, SortedQueue),

    search(SortedQueue, Goal, Path, Cost).
