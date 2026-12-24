domains
    student, course = symbol

predicates
    enrolled(student, course)

clauses
    enrolled(rahul, ai).
    enrolled(aman, python).
    enrolled(priya, java).
    enrolled(rahul, python).
    enrolled(rohan, java).

goal
    enrolled(rahul, Course).