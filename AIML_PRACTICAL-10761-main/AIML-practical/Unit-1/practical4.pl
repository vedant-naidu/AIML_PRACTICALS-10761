
% College Timetable Knowledge Base

% faculty(Name).
faculty(amit).
faculty(neha).
faculty(rahul).
faculty(priya).

% subject(SubjectName).
subject(java).
subject(python).
subject(dsa).
subject(ai).

% classroom(Room).
classroom(room101).
classroom(room102).
classroom(room103).
classroom(room104).

% timetable(Faculty, Subject, Day, Time, Room).

timetable(amit, java, monday, 9, room101).
timetable(neha, python, monday, 10, room102).
timetable(rahul, dsa, tuesday, 9, room103).
timetable(priya, ai, tuesday, 11, room104).
timetable(amit, java, wednesday, 10, room101).
timetable(neha, python, thursday, 9, room102).
timetable(rahul, dsa, friday, 11, room103).
timetable(priya, ai, friday, 10, room104).


% RULES

% Find subjects taught by a faculty member
faculty_subject(F, S) :-
    timetable(F, S, _, _, _).

% Find faculty teaching a particular subject
subject_faculty(S, F) :-
    timetable(F, S, _, _, _).

% Find classroom of a subject
subject_room(S, R) :-
    timetable(_, S, _, _, R).

% Find timetable of a faculty member
faculty_timetable(F, S, D, T, R) :-
    timetable(F, S, D, T, R).

% Find classes scheduled on a particular day
day_timetable(D, F, S, T, R) :-
    timetable(F, S, D, T, R).

% Find subjects scheduled in a particular classroom
room_timetable(R, F, S, D, T) :-
    timetable(F, S, D, T, R).

