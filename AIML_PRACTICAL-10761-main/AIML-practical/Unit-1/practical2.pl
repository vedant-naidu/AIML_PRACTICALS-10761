
% Basic Arithmetic Operations

add(X, Y, Z) :-
    Z is X + Y.

subtract(X, Y, Z) :-
    Z is X - Y.

multiply(X, Y, Z) :-
    Z is X * Y.

divide(X, Y, Z) :-
    Y =\= 0,
    Z is X / Y.


% Factorial of a Number

factorial(0, 1).

factorial(N, F) :-
    N > 0,
    N1 is N - 1,
    factorial(N1, F1),
    F is N * F1.


% Fibonacci Series

fibonacci(0, 0).

fibonacci(1, 1).

fibonacci(N, F) :-
    N > 1,
    N1 is N - 1,
    N2 is N - 2,
    fibonacci(N1, F1),
    fibonacci(N2, F2),
    F is F1 + F2.


% Generate Fibonacci Series

fib_series(N) :-
    fib_loop(0, N).

fib_loop(I, N) :-
    I < N,
    fibonacci(I, F),
    write(F),
    write(' '),
    I1 is I + 1,
    fib_loop(I1, N).

fib_loop(N, N).
