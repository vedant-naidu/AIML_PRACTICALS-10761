
% 1. Append two lists

append_list([], L, L).

append_list([H|T], L, [H|R]) :-
    append_list(T, L, R).


% 2. Reverse a list

reverse_list([], []).

reverse_list([H|T], R) :-
    reverse_list(T, RT),
    append_list(RT, [H], R).


% 3. Search an element in a list

search_list(X, [X|_]).

search_list(X, [_|T]) :-
    search_list(X, T).
