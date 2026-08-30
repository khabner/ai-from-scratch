% cult of the lamb

% Characters existing in the game
character(lamb).
character(zebra).
character(unicorn).
character(hippo).
character(fox).
character(bear).
character(wolf).
character(knucklebone_player).

% Bad guys in the game with their health points
badguy(leshy, 10).
badguy(heket, 20).
badguy(kallamar, 50).
badguy(shamura, 100).
badguy(narinder, 200).

is_follower(Follower) :- character(Follower), Follower \= lamb, Follower \= knucklebone_player.

% All buldings in the lambs village
% building(follower_house).
building(mine).
building(sawmill). 
building(cell).
building(farm).
building(hospital).
building(church).

% Resources for creating buildings
resources(wood).
resources(stone).
resources(web).
resources(iron).

% Resources that are important only for knucklebone player
rubish_resources(gold).
rubish_resources(fish).

% Abilities of the characters
able_to(lamb, create_building).
able_to(lamb, recruit_follower).
able_to(lamb, fight).
able_to(lamb, sacrifice).
able_to(lamb, deprive_the_freedom).
able_to(lamb, play_dice).
able_to(lamb, heal).

able_to(knucklebone_player, play_dice).

able_to(zebra, fight).
able_to(zebra, pray).
able_to(zebra, cultivate).
able_to(unicorn, pray).
able_to(hippo, pray).
able_to(hippo, cultivate).
able_to(fox, pray).
able_to(fox, saw).
able_to(bear, pray).
able_to(bear, create_building).
able_to(bear, cultivate).
able_to(wolf, pray).
able_to(wolf, dig).

% Conditions of the followers
condition(zebra, ill).
condition(hippo, hungry).
condition(bear, ok).
condition(wolf, unprayful).
condition(fox, tired).
condition(unicorn, ok).
condition(lamb, ok).

% Weapons for the lambs fight
weapon(sword, 20).
weapon(axe, 30).
weapon(superpower, 100).

% Weapons types
type(default, 0).
type(vampiric, 10).  
type(bane, 20).
type(necromantic, 30).
type(zealous, 40).
type(godly, 50).


% Requirements for the buildings
requirement(church, [wood, stone]).
requirement(follower_house, [wood, stone, web]).
requirement(farm, [wood]).
requirement(mine, [stone, iron]).
requirement(cell, [wood, stone]).
requirement(hospital, [wood, stone]).
requirement(sawmill, [wood, stone]).

:- dynamic condition/2.

% Rules for the game

% Rule for building a building
can_build_building(Player, Building, Resources) :- 
    assertz(condition(Player, tired)),
    assertz(building(Building)),
    able_to(Player, create_building), 
    building(Building), 
    requirement(Building, Resources), 
    condition(Player, ok).

% Rule for follower to work
follower_can_work(Follower, Building) :-
    is_follower(Follower),
    building(Building),
    condition(Follower, ok).

% Rule for follower to pray
follower_can_pray(Follower) :-
    is_follower(Follower),
    able_to(Follower, pray),
    building(church),
    \+ condition(Follower, unprayful).

% If a follower is hungry, they must work on the farm to gather food
follower_must_work_farm(Follower) :-
    is_follower(Follower),
    condition(Follower, hungry),
    building(farm),
    able_to(Follower, cultivate).

% The character can heal a follower only if there is a hospital in the village
can_heal(Character, Follower) :-
    is_follower(Follower),
    able_to(Character, sacrifice),
    condition(Follower, ill),
    building(hospital),
    able_to(Character, heal).

% A sacrifice can only be performed if the follower is in bad condition
can_sacrifice(Character, Follower) :-
    is_follower(Follower),
    able_to(Character, sacrifice),
    (condition(Follower, ill) ; condition(Follower, hungry) ; condition(Follower, unprayful)).

% The character can deprive follower of freedom if the follower is disobedient or in unprayful condition
can_deprive_freedom(Character, Follower) :-
    building(cell),
    is_follower(Follower),
    able_to(Character, deprive_the_freedom),
    (condition(Follower, unprayful) ; condition(Follower, disobedient)).

% The character can recruit a follower if the follower is in good condition
can_create_helper(Character, Follower) :-
    able_to(Character, recruit_follower),
    \+ can_deprive_freedom(Character, Follower),
    \+ can_sacrifice(Character, Follower).

% The character can fight only if he has a weapon
can_win_fight(Player, Badguy, Weapon, Type) :- 
    type(Type, Bust),
    badguy(Badguy, Health),
    able_to(Player, fight),
    weapon(Weapon, Power), 
    Power + Bust >= Health.

% The rule for playing dice
can_play_dice(Player1, Player2, Resources) :-
    able_to(Player1, play_dice),
    able_to(Player2, play_dice),
    rubish_resources(Resources), 
    Player1 \= Player2.