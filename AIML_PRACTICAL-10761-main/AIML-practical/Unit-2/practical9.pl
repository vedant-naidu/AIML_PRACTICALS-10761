
% Hill Climbing Algorithm in Prolog

% Objective function
value(X, Y) :-
    Y is -((X - 5) * (X - 5)) + 25.

% Generate neighbouring states
neighbour(X, N) :-
    N is X + 1.

neighbour(X, N) :-
    N is X - 1.

% Hill climbing algorithm
hill_climb(X, BestX, BestValue) :-

    value(X, CurrentValue),

    findall(V-N,
        (neighbour(X, N),
         N >= 0,
         N =< 10,
         value(N, V),
         V > CurrentValue),
        Neighbours),

    ( Neighbours = [] ->
        BestX = X,
        BestValue = CurrentValue
    ;
        keysort(Neighbours, Sorted),
        last(Sorted, _-Next),
        hill_climb(Next, BestX, BestValue)
    ).

% Start search
start :-
    hill_climb(0, X, V),
    write('Optimal Solution X = '),
    write(X),
    nl,
    write('Maximum Value = '),
    write(V).
