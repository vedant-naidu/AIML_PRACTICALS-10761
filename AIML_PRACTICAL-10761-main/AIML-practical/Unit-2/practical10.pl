
% Simulated Annealing in Prolog

:- use_module(library(random)).

% Objective function
value(X, Y) :-
    Y is -((X - 5) * (X - 5)) + 25.

% Generate random neighbour
neighbour(X, N) :-
    random_member(Step, [-1, 1]),
    N is X + Step,
    N >= 0,
    N =< 10.

% Simulated Annealing
anneal(X, T, BestX, BestValue) :-

    value(X, CurrentValue),

    ( T < 0.1 ->
        BestX = X,
        BestValue = CurrentValue
    ;
        neighbour(X, N),
        value(N, NewValue),

        Difference is NewValue - CurrentValue,

        ( Difference >= 0 ->
            Next = N
        ;
            Probability is exp(Difference / T),
            random(R),
            ( R < Probability ->
                Next = N
            ;
                Next = X
            )
        ),

        NewT is T * 0.9,
        anneal(Next, NewT, BestX, BestValue)
    ).

% Start the algorithm
start :-
    anneal(0, 10, X, V),
    write('Optimal Solution X = '),
    write(X),
    nl,
    write('Maximum Value = '),
    write(V).
