
% Map Coloring using CSP and Backtracking

% Available colors
color(red).
color(green).
color(blue).

% Adjacent regions
adjacent(a, b).
adjacent(a, c).
adjacent(b, c).
adjacent(b, d).
adjacent(c, d).
adjacent(c, e).
adjacent(d, e).

% Check that adjacent regions
% have different colors
different(X, Y) :-
    X \= Y.

% Main map coloring predicate
map_coloring(A, B, C, D, E) :-

    % Assign colors
    color(A),
    color(B),
    color(C),
    color(D),
    color(E),

    % Check constraints
    different(A, B),
    different(A, C),
    different(B, C),
    different(B, D),
    different(C, D),
    different(C, E),
    different(D, E).
