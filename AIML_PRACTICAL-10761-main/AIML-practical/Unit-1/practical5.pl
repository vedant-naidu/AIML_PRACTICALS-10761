
% Student Performance Analysis

% Facts: student(Name, Marks).

student(amit, 95).
student(rahul, 85).
student(neha, 72).
student(priya, 65).
student(rohit, 35).
student(ankit, 28).
student(sumit, 80).


% Rule: Identify Toppers

topper(Name) :-
    student(Name, Marks),
    Marks >= 80.


% Rule: Identify Average Performers

average_performer(Name) :-
    student(Name, Marks),
    Marks >= 40,
    Marks < 80.


% Rule: Identify Failed Students

failed_student(Name) :-
    student(Name, Marks),
    Marks < 40.


% Rule: Display Student Result

result(Name, Marks, topper) :-
    student(Name, Marks),
    Marks >= 80.

result(Name, Marks, average) :-
    student(Name, Marks),
    Marks >= 40,
    Marks < 80.

result(Name, Marks, failed) :-
    student(Name, Marks),
    Marks < 40.
