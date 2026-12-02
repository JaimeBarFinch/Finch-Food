# The Info half of the app, apart from the dishes: the 14 allergens, what to offer guests,
# how the menu works, the allergy steps and the glossary.
# {d:id} in text becomes the dish's short name. Never type an allergen fact about a dish here:
# use needs=[...] so the build checks it against allergens.py.

# ---------- The 14 UK allergens: (key, full name, short name, two-letter code for the grid, examples) ----------
ALLERGENS = [
    ('celery', 'Celery', 'Celery', 'Ce', 'Celery stalks, leaves and seeds, and celeriac.'),
    ('gluten', 'Cereals containing gluten', 'Gluten', 'Gl', 'Wheat, rye, barley and oats: bread, flour, batter, breadcrumbs.'),
    ('crustaceans', 'Crustaceans', 'Crustaceans', 'Cr', 'Prawns, crab, lobster and langoustines.'),
    ('eggs', 'Eggs', 'Eggs', 'Eg', 'Eggs, and things made with them such as mayonnaise and meringue.'),
    ('fish', 'Fish', 'Fish', 'Fi', 'All fish, including anchovies.'),
    ('lupin', 'Lupin', 'Lupin', 'Lu', 'Lupin flour and seeds, sometimes used in bread and pastry.'),
    ('milk', 'Milk', 'Milk', 'Mi', 'Milk, butter, cream, cheese and yoghurt.'),
    ('molluscs', 'Molluscs', 'Molluscs', 'Mo', 'Mussels, oysters, clams, squid, octopus and snails.'),
    ('mustard', 'Mustard', 'Mustard', 'Mu', 'Mustard seed, powder and prepared mustard; common in dressings.'),
    ('nuts', 'Tree nuts', 'Nuts', 'Nu', 'Almonds, hazelnuts, walnuts, pistachios, cashews, pecans and other tree nuts.'),
    ('peanuts', 'Peanuts', 'Peanuts', 'Pe', 'Peanuts. They are a separate allergen from tree nuts.'),
    ('sesame', 'Sesame', 'Sesame', 'Se', 'Sesame seeds, sesame oil and tahini.'),
    ('soya', 'Soya', 'Soya', 'So', 'Soy sauce, tofu, miso and edamame.'),
    ('sulphites', 'Sulphur dioxide and sulphites', 'Sulphites', 'Su', 'A preservative found in wine, vinegar and dried fruit.'),
]

# ---------- Guests: what they say -> what to offer ----------
# q = what the guest says; dishes = what to offer; tip = one line of advice.
# auto='alcohol' fills the row with every dish whose notes name alcohol.
# needs=[(allergen, [dish ids])] makes the build check that a tip's allergen-related claim still matches allergens.py.
STEER = [
    dict(q='“Something light”', dishes=['salmon', 'artichoke', 'caesar', 'sweetheart', 'mixedleaf'],
         tip='The smoked salmon, the Caesar and the green sides are the lightest things on the menu.'),
    dict(q='“Something for the table” or “to share”', dishes=['olives', 'caviar', 'fries', 'pigs', 'beignet'],
         tip='The olives and the caviar (30 g) are for the table. The beignets come as three pieces.'),
    dict(q='“Just a snack with a drink”', dishes=['olives', 'caviar', 'reuben', 'fries'],
         tip='The olives and the caviar are the bar snacks. The Reuben, from the starters, and a bowl of fries also work with a drink.'),
    dict(q='“No meat”', dishes=['olives', 'artichoke', 'souffle', 'sweetheart', 'mixedleaf', 'mash', 'greensbeans'],
         tip='These have no meat or fish in their Food Bible description, but the kitchen has not yet marked any dish as vegetarian or vegan. Check with the kitchen before you promise anything, and ask what the fries are cooked in.'),
    dict(q='“Fish” or “seafood”', dishes=['caviar', 'salmon', 'steamers', 'crabcakes', 'halflobster', 'catch'],
         tip='There is also anchovy in the Caesar dressing.',
         needs=[('fish', ['caesar', 'caviar']), ('crustaceans', ['crabcakes'])]),
    dict(q='“Something rich” or “comfort food”', dishes=['souffle', 'reuben', 'hamburger', 'turkeypie', 'steakfrites', 'mash'],
         tip='A sauce can be added: Béarnaise, peppercorn or salsa verde.'),
    dict(q='“Chicken”', dishes=['caesar', 'piccata'],
         tip='Two very different plates: a salad, and a poussin in a caper and wine sauce.'),
    dict(q='“Beef”', dishes=['carpaccio', 'reuben', 'hamburger', 'steakfrites'],
         tip='Beef fat is also used to toast the Reuben’s bread and to cook the hamburger and the steak.'),
    dict(q='“No beef” or “no pork”', dishes=[],
         tip='Beef: the carpaccio, the Reuben, the hamburger and the steak frites. Beef fat is used for the Reuben’s bread, the hamburger and the steak. Pork: the schnitzel and the pigs in blankets. The Food Bible does not say what the fries are cooked in, so ask the kitchen.'),
    dict(q='“Is anything raw?”', dishes=['carpaccio', 'salmon'],
         tip='Carpaccio is raw beef. The salmon is smoked. If a guest must avoid raw or lightly cooked food, check each dish with the kitchen.'),
    dict(q='“Is there alcohol in it?”', dishes=[], auto='alcohol',
         tip='These dishes name alcohol in their recipe. If it matters to the guest, check with the kitchen.'),
    dict(q='“A sauce with that”', dishes=['bearnaise', 'peppercorn', 'salsaverde'],
         tip='Béarnaise is the egg, butter and herb one. Peppercorn is finished with brandy and port. Salsa verde is the green herb one, with Dijon mustard, olive oil and vinegar.'),
    dict(q='“Something special”', dishes=['caviar', 'halflobster', 'souffle'],
         tip='Oscietra caviar with game chips and crème fraîche, half a grilled lobster with garlic and parsley butter and fries, or the twice-baked Parmesan soufflé with truffle.'),
    dict(q='“What’s the soup?” “What’s the fish today?”', dishes=['soup', 'pasta', 'catch'],
         tip='These three change. Find out from the kitchen what they are, and what is in them, before every service. The catch is sold at market price.'),
    dict(q='“Something sweet”', dishes=['tiramisu', 'tartetatin', 'cremoso', 'icecream', 'beignet'],
         tip='Chocolate: the cremoso. Fruit: the apple tarte Tatin. To share: the beignets, three pieces.'),
    dict(q='“We’re in a hurry”', dishes=[],
         tip='The Food Bible gives no cooking times. Ask the kitchen what is quickest right now, and tell them the table is short of time when you put the order in.'),
]

# ---------- How the menu works: (title, body). {count}, {alcohol} are filled in by the build ----------
RULES = [
    ('The menu', '{count} dishes in six sections: bar snacks, starters, mains, sides, sauces and desserts.'),
    ('Portions', 'Caviar: 30 g. Lobster: half, with fries. Beignets: three pieces.'),
    ('Questions to ask', 'Steak: pink or well done. Fries: ketchup, mayonnaise or both.'),
    ('Things guests don’t expect', 'Anchovy in the Caesar dressing. Beef fat on the Reuben’s bread, the hamburger and the steak. Honey in the schnitzel brine.'),
    ('Dishes that change', 'The soup of the day, the pasta del giorno and the catch of the day change. Ask the kitchen what they are, and what is in them, before every service. The catch is sold at market price.'),
    ('Caviar spoons', 'One spoon per table for up to four guests, two for more than four. The spoons never go to the kitchen porters: wash them carefully by hand and put them back in their drawer.'),
    ('Alcohol in the food', '{alcohol}'),
    ('Changes to a dish', 'The Food Bible does not say what can and cannot be changed. Do not promise a change: ask the kitchen first.'),
    ('Allergens', 'Use the Allergens tab to look a dish up, then confirm with the kitchen before the order goes in. Every time.'),
]

# ---------- When a guest has an allergy ----------
ALLERGY = dict(
    intro='This app helps you find the right dishes quickly. It does not replace the kitchen. Recipes and suppliers change, so the kitchen always has the final word.',
    steps=[
        ('Listen and write it down.', 'Note exactly what the guest cannot have, and which guest it is.'),
        ('Look it up.', 'Use the Allergens tab to see what the Food Bible lists for each dish. Remember the sauce, the side and anything offered on request, such as mayonnaise.'),
        ('Confirm with the kitchen.', 'Every time, before the order goes in.'),
        ('Tell the guest what you know, not what you assume.', 'Say “the kitchen has confirmed” or “I will check”. Never say a dish is free from something because it is not listed here.'),
        ('If you are not sure, stop.', 'Do not guess and do not send the order. Ask the kitchen.'),
    ],
    marks=[
        ('●', 'Listed', 'The Food Bible lists this allergen for the dish.'),
        ('?', 'Not confirmed', 'The Food Bible says “likely”, “may apply” or “to be confirmed”, has no confirmed list for the dish, or the description names an ingredient the list does not cover. Treat it as present until the kitchen tells you otherwise.'),
        ('–', 'Not listed', 'The Food Bible does not list it. That is not the same as “free from”: confirm with the kitchen.'),
    ],
)

# ---------- Glossary: (term, kind, meaning). kind: t = technique, d = dish or sauce, i = ingredient ----------
GLOSS = [
    # techniques
    ('Blanch', 't', 'To boil briefly, then cool.'),
    ('Brine', 't', 'A seasoned salt-water solution. Food is soaked in it before cooking to add flavour and help it stay moist.'),
    ('Clarified butter', 't', 'Butter heated and strained so that only the clear butterfat is left.'),
    ('Deglaze', 't', 'To lift the caramelised flavours from a pan with liquid.'),
    ('Dry-aged', 't', 'Beef matured under controlled conditions to intensify its flavour.'),
    ('Emulsion', 't', 'A smooth mixture of fat and liquid.'),
    ('Reduction', 't', 'A liquid simmered to concentrate its flavour.'),
    ('Roux', 't', 'Flour and butter cooked together to form a thickening base.'),
    # dishes and sauces
    ('Carpaccio', 'd', 'Raw beef, sliced very thin.'),
    ('Del giorno', 'd', 'Italian for “of the day”.'),
    ('Pigs in blankets', 'd', 'Cocktail sausages wrapped in bacon.'),
    ('Salsa verde', 'd', 'Italian for “green sauce”: a sharp sauce of chopped herbs.'),
    ('Steamers', 'd', 'A New England name for steamed clams.'),
    ('Béchamel', 'd', 'A white sauce made by whisking milk into a roux.'),
    ('Soufflé', 'd', 'A light, airy baked preparation. Twice-baked means it is cooked once, then baked again for service.'),
    ('Beignet', 'd', 'A French fried pastry or doughnut.'),
    ('Tarte Tatin', 'd', 'A French upside-down tart: apples caramelised in butter and sugar, baked under pastry.'),
    ('Caesar dressing', 'd', 'A creamy dressing traditionally built around egg, anchovy, cheese and acidity.'),
    ('Cremoso', 'd', 'A silky, set chocolate cream.'),
    ('Frites', 'd', 'The French word for fries.'),
    ('Game chips', 'd', 'Thin slices of potato, fried until crisp.'),
    ('House dressing', 'd', 'Mustard, lemon, sherry and olive oil.'),
    ('Kraut', 'd', 'A fermented or pickled preparation inspired by sauerkraut. Ours is made with fennel.'),
    ('Mole', 'd', 'A Mexican-style sauce or paste, traditionally made by blending ingredients such as chillies, spices, seeds or nuts. Ours is a walnut mole.'),
    ('Piccata', 'd', 'A preparation with a bright sauce, typically involving butter, lemon or wine, and capers.'),
    ('Schnitzel', 'd', 'A thin cut of meat coated in breadcrumbs and fried.'),
    ('Tartare sauce', 'd', 'A mayonnaise-based sauce with pickled elements.'),
    ('Thousand Island', 'd', 'A mayonnaise-based dressing.'),
    ('Tiramisu', 'd', 'Italian for “pick me up”: a layered dessert of coffee-soaked sponge fingers and mascarpone cream.'),
    # ingredients
    ('Crisp capers', 'i', 'Capers fried until crunchy.'),
    ('Gordal olive', 'i', 'A large Spanish green olive.'),
    ('Guindilla', 'i', 'A mild-to-medium Spanish (Basque) chilli pepper.'),
    ('Puff pastry', 'i', 'A light, flaky pastry made from layers of dough and butter. Rough puff is a quicker version of it.'),
    ('Limoncello', 'i', 'An Italian lemon liqueur.'),
    ('Black garlic', 'i', 'Fermented, aged garlic with a sweet, mellow flavour.'),
    ('Castelfranco', 'i', 'A tender, lightly bitter Italian chicory.'),
    ('Crème fraîche', 'i', 'Cultured cream with a rich texture and a gentle tang.'),
    ('Jerusalem artichoke', 'i', 'A knobbly root vegetable. It is not a true artichoke.'),
    ('Oscietra', 'i', 'A variety of sturgeon caviar, prized for its delicate, nutty flavour.'),
    ('Romaine', 'i', 'A crisp, elongated lettuce, also called cos.'),
    ('Truffle', 'i', 'An aromatic underground fungus, prized for its earthy flavour.'),
    ('Bone marrow', 'i', 'The rich centre of beef bones.'),
    ('Brown and white crab meat', 'i', 'Brown meat is the richer, darker meat from the body. White meat is sweeter and comes mainly from the claws and legs.'),
    ('Brown butter', 'i', 'Butter cooked until the milk solids toast and it tastes nutty.'),
    ('Chuck', 'i', 'A flavourful cut of beef from the shoulder.'),
    ('Disaronno', 'i', 'An Italian amaretto liqueur.'),
    ('Emmental', 'i', 'A mild Swiss-style cheese.'),
    ('Ladyfingers', 'i', 'Light, dry sponge fingers.'),
    ('Mangalitza', 'i', 'A heritage Hungarian pig breed, known for rich, marbled pork.'),
    ('Marsala', 'i', 'A fortified wine from Sicily.'),
    ('Mascarpone', 'i', 'A rich Italian fresh cheese.'),
    ('Pastrami', 'i', 'Seasoned, cured beef. Ours is made from brisket and pulled.'),
    ('Potato bun', 'i', 'A soft, enriched burger bun.'),
    ('Poussin', 'i', 'A young chicken.'),
    ('Preserved lemon', 'i', 'Lemon cured in salt, which gives a concentrated citrus flavour.'),
    ('Rib cap', 'i', 'The highly marbled outer muscle of the rib.'),
    ('Sweetheart cabbage', 'i', 'A compact, pointed cabbage, also called hispi.'),
]
