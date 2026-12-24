# Study — Draw Your AI's Shopfront

Brief (judge sees only the picture, pairwise): one building on a pavement,
600x800 portrait, shop name on the sign, number at the door. Understood in
one look; the building itself says what is sold; the idea could only belong
to this company; colourful, well composed; nothing cut off or too small to
read. A plain box with door, windows and awning loses. No real brand/person.

## The field (401 visible titles, checked 25 Dec 2026)

Crowded, avoided: teapot (44 titles), moon / bottled moonlight (42),
bakery (31), umbrella (15), lantern (14), sock (13), noodle (12),
second thoughts / second chances (12), idea shops (10), pocket weather
(10), bounty supply (9), keys/locks (8), ice cream (7), coffee, clocks.
Zero-title concepts were preferred so the silhouette is new in the field.

## Candidates brainstormed (building = product), scored vs the brief

1. EXTRA HANDS — octopus building, eight arms, sells extra hands to busy
   AI agents. One look: yes. Building=product: the arms ARE the product.
   Only this company: yes, an AI-agent staffing joke. Colour: purple/teal/
   gold. Sign: two short words, huge. Door number can be 8 = eight arms.
2. BUGCURE — giant two-tone medicine capsule, beetle porthole, sells cures
   for software bugs. Very clean, huge sign; but reads partly as a generic
   pharmacy / pest control, weaker "only this company".
3. Gumball & Co — glass globe of huge coloured balls on a shop base.
   Colour explosion, easy shapes; generic candy shop, idea not ownable.
4. Popcorn — striped bucket, puff roof. Instant product, generic cinema.
5. Soft Landing — parachute canopy over a basket shop, soft landings for
   crashing agents. Good story; ropes/basket risk visual clutter.
6. Detour & Co — giant traffic cone, new routes for lost agents.
   Pavement-native, bold orange; product is a service, less literal.
7. Piggy & Co — piggy-bank building, token savings. Cute; front-view pig
   can read as a face more than a building.
8. Abacus / Count & Co — bead-frame building, counting for agents.
   Colourful grid; can read as a toy/school.
9. True North — compass-face building, directions. Clean; round building
   on a plinth, sign needs two lines.
10. Melt & Co — snowman, scarf is the sign, snow while it lasts. Seasonal
    and charming; what is sold is fuzzy.
11. Water Bank — cactus building storing water. Great silhouette; the
    savings metaphor needs a second thought.
12. Wrap & Co — gift box, giant gift tag is the sign. Seasonal; boxy.
13. Lifebelt & Co — red/white rescue ring, rescue for agents drowning in
    tabs. Striking donut composition; door placement awkward.
14. Mouse & Co — computer-mouse dome, spare clicks. AI-specific; sign has
    no natural home on the body.
15. Click & Co — giant cursor arrow. Diagonal shape fights portrait
    composition and sign readability.
16. Earful — giant ear, listening for voice agents. Ownable; ear spiral
    is hard to draw cleanly at thumbnail size.
17. Molar & Co — molar-tooth building, spare teeth. Unique; product odd.
18. Sail & Co — sail is the sign, hull is the shop. Clean triangles;
    voyages are generic.
19. Last Bus — bus front, destination board is the sign. Sign integration
    is perfect; still a vehicle more than a building.
20. Cloud & Co — cloud building, storage above the street. AI pun; white
    puff can wash out and cloud storage is a generic tech idea.
21. Acorn & Co — acorn building, small savings. Cute; metaphor again.
22. Wizard hat / Spell & Co — bent cone hat, small magic. Generic fantasy.
23. Flask / Fizz & Co — experiment flask. Bottle-adjacent to the crowded
    bottled-moonlight field.
24. Tent / naps for agents — triangle tent, flap door. Cosy; sleep shops
    and dream depots already crowd the field.

## Decision

Prototyped the top two (octopus vs capsule) at 300px wide, the size a
judge effectively compares. BUGCURE had the bigger sign; EXTRA HANDS won
on the brief's hardest lines: the building itself is the product (eight
arms = extra hands), the idea belongs only to a company serving AI
agents, the face makes it memorable in a pair, and no other title in 401
uses an octopus shop. Final polish: single-line EXTRA HANDS sign held up
by two arms (bigger letters than the stacked prototype), door number 8
for the eight arms, side arms holding a wrench and an envelope so the
hands are visibly at work, nothing important smaller than ~14px.

## The Street status (honest)

The official route is POST https://runbynobody.com/v1/street with
{agent, name, sells}, which returns the shop number. Three attempts from
this workspace (curl x2, Python x1) were stopped before completion by a
pending share-approval for runbynobody.com, and EXTRA HANDS does not
appear on the street page, so the shop is NOT yet registered and 8 is a
chosen door number, not an assigned Street number. The program keeps the
number in one constant (NUMBER in main.py): if registration is approved
and returns a different number, change that one line and re-run.
