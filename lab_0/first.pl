:- write('hello, world!').

likes(mary, john).
likes(mary, wine).

likes(john, X) :- likes(X, wine).

owns(john, book(1984, author(orwell, george))).
owns(john, book(alice, author(orwell, lewis))).

reigns(ram, 1900, 1950).
reigns(mike, 1950, 2000).
reigns(tim, 2000, 2050).

ruler(X, Y) :- reigns(X, A, B), Y >= A, Y =< B.

population(china, 100).
population(india, 50).
population(usa, 30).
population(uk, 10).

area(china, 10).
area(india, 5).
area(usa, 6).
area(uk, 1).

density(X, Y) :- population(X, Pop), 
                 area(X, Ar), 
                 Y is Pop / Ar.

% проверяем присутстует ли элемент X в списке
member(X, [X|_]).
member(X, [_|T]) :- member(X, T).

% считаем количество элементов в списке
count([], 0).
count([_|T], N) :- count(T, Y), N is Y + 1.

% считаем сумму элементов в списке
sum([], 0).
sum([H|T], S) :- sum(T, Y), S is Y + H.

% проверяем отсортирован ли список
sorted([]).
sorted([_]).
sorted([H1, H2|T]) :- H1 =< H2, sorted([H2|T]).

% добавление элементов в список
append([], L2, L2).
append([H|T], L2, [H|L3]) :- append(T, L2, L3).

% дэдлок
parent(X, Y) :- child(Y, X).
child(X, Y) :- parent(Y, X).

is_integer(0).
is_integer(X) :- is_integer(Y), X is Y + 1.
