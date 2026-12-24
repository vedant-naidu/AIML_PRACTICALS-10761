
% N-Queens Problem using Backtracking

% Main predicate
n_queens(N, Solution) :-
    numlist(1, N, Columns),
    permutation(Columns, Solution),
    safe(Solution).

% Check whether all queens are safe
safe([]).

safe([Queen|Rest]) :-
    safe(Rest),
    no_attack(Queen, Rest, 1).

% Check diagonal safety
no_attack(_, [], _).

no_attack(Queen, [Next|Rest], Distance) :-
    Queen =\= Next + Distance,
    Queen =\= Next - Distance,
    NextDistance is Distance + 1,
    no_attack(Queen, Rest, NextDistance).
