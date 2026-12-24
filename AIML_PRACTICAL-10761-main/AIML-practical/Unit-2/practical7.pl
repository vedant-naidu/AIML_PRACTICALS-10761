
% Greedy Best First Search in Prolog

% Graph connections
edge(a, b).
edge(a, c).
edge(b, d).
edge(b, e).
edge(c, f).
edge(c, g).
edge(d, h).
edge(e, h).
edge(f, h).
edge(g, h).

% Heuristic values
heuristic(a, 7).
heuristic(b, 6).
heuristic(c, 4).
heuristic(d, 5).
heuristic(e, 3).
heuristic(f, 2).
heuristic(g, 6).
heuristic(h, 0).

% Main search predicate
greedy(Start, Goal, Path) :-
    search([[Start]], Goal, RevPath),
    reverse(RevPath, Path).

% Goal checking
search([[Goal|Rest]|_], Goal, [Goal|Rest]).

% Expand nodes
search([Path|Queue], Goal, Result) :-
    Path = [Current|_],
    findall([Next|Path],
            (edge(Current, Next),
             \+ member(Next, Path)),
            Children),
    add_heuristic(Children, Sorted),
    append(Queue, Sorted, NewQueue),
    search(NewQueue, Goal, Result).

% Sort children by heuristic
add_heuristic(Children, Sorted) :-
    findall(H-Path,
            (member(Path, Children),
             Path = [Node|_],
             heuristic(Node, H)),
            Pairs),
    keysort(Pairs, Ordered),
    extract_paths(Ordered, Sorted).

% Extract paths
extract_paths([], []).
extract_paths([_-Path|Rest], [Path|Paths]) :-
    extract_paths(Rest, Paths).
