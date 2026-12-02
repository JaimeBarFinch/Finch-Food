# Bar snacks and starters, in the order of the menu (2 December 2026). Staff notes for each dish, written from the Food Bible.
#
# Fields (the same pattern as the wine app's wines_*.py):
#   section  which part of the menu
#   name     the dish as it is named on the menu
#   short    a short name for chips and quizzes
#   sell     ONE honest line a waiter can say out loud
#   plate    what is on the plate
#   making   how it is made, in front-of-house language (optional)
#   portion  how many pieces, or the sizes (optional)
#   service  cutlery and what to offer (optional)
#   flag     anything a guest may not expect (optional)
#   alcohol  the alcohol named in the recipe (optional)
#   terms    glossary entries (from content_guide.GLOSS) worth knowing for this dish
#   wines    suggested wines: (wine app id, why). Checked against data/wine-list-snapshot.json
#   with_    other dishes on the menu that are served as part of this one (their allergens are checked too)
#
# NEVER write allergens here. They live in allergens.py and nowhere else.
# Do not write "gluten-free", "dairy-free", "safe for ..." or anything like it: the build refuses.

D = {
    # ------------------------------------------------------------ bar snacks
    'olives': dict(section='snacks', name='Olives & nuts', short='Olives & nuts',
        sell='Gordal olives marinated with shallots, garlic, rosemary and guindilla peppers.',
        plate='Gordal olives marinated with shallots, garlic, rosemary and guindilla peppers.',
        terms=['Gordal olive', 'Guindilla'],
        flag='The menu calls this “Olives & nuts”, but the kitchen’s description covers only the olives. Ask the kitchen which nuts are served with it.',
        wines=[('w069', 'White Port is a classic with olives and salty snacks.')]),
    'caviar': dict(section='snacks', name='Oscietra caviar (30 g)', short='Oscietra caviar',
        sell='30 g of Oscietra caviar, served with game chips, crème fraîche and chives.',
        plate='30 g of Oscietra caviar, served with game chips, crème fraîche and chives.',
        portion='30 g.',
        service='One caviar spoon per table for up to four guests. Two spoons for more than four.',
        flag='Caviar spoons must not be sent to the kitchen porters. Wash them carefully by hand and put them back in their drawer.',
        terms=['Oscietra', 'Game chips', 'Crème fraîche'],
        wines=[('w060', 'A crisp Blanc de Blancs Champagne.'),
               ('w067', 'For a table that wants the grandest bottle with caviar.')]),

    # ------------------------------------------------------------ starters
    'reuben': dict(section='starters', name='The Reuben', short='The Reuben',
        sell='Pulled pastrami and Emmental in sourdough toasted in beef fat, on fennel kraut with Thousand Island.',
        plate='Pulled pastrami, made from beef brisket, and Emmental cheese between slices of multigrain sourdough toasted in beef fat. It is served over fennel kraut dressed with Thousand Island.',
        flag='The bread is toasted in beef fat.',
        terms=['Pastrami', 'Emmental', 'Kraut', 'Thousand Island'],
        wines=[('w036', 'A juicy, savoury red that stands up to pastrami.'),
               ('w006', 'A textured natural white for cured meat and pickles. Offer a taste first.')]),
    'salmon': dict(section='starters', name='Smoked salmon', short='Smoked salmon',
        sell='Thinly sliced smoked salmon, dressed with olive oil, crispy capers, lemon zest and dill.',
        plate='Thinly sliced smoked salmon, dressed with olive oil, crispy capers, lemon zest and dill.',
        terms=['Crisp capers'],
        wines=[('w007', 'Unoaked Chardonnay: crisp with smoked fish.'),
               ('w060', 'A crisp Blanc de Blancs Champagne.')]),
    'soup': dict(section='starters', name='Soup of the day', short='Soup of the day',
        sell='Today’s soup: ask the kitchen what it is before service.',
        plate='The soup changes. Ask the kitchen what today’s soup is and what is in it.',
        flag='It changes, so its ingredients change with it. Check with the kitchen every day.'),
    'carpaccio': dict(section='starters', name='Beef carpaccio', short='Beef carpaccio',
        sell='Thinly sliced beef fillet, finished with olive oil, sea salt and horseradish.',
        plate='Thinly sliced beef fillet, finished with olive oil, sea salt and horseradish.',
        flag='Carpaccio is raw beef.',
        terms=['Carpaccio'],
        wines=[('w036', 'Gamay with some grip, for raw beef.'),
               ('w026', 'A light, fresh red that will not swamp the beef.')]),
    'steamers': dict(section='starters', name='New England steamers', short='New England steamers',
        sell='Clams steamed with garlic and parsley butter.',
        plate='Clams steamed with garlic and parsley butter.',
        flag='These are the steamed clams under a new name: “steamers” is the New England word for them.',
        terms=['Steamers'],
        wines=[('w001', 'Light, salty and very fresh: made for shellfish.'),
               ('w013', 'Crisp Sauvignon Blanc for shellfish.')]),
    'crabcakes': dict(section='starters', name='Dorset crab cakes', short='Crab cakes',
        sell='Crab cakes of brown and white Dorset crab with a preserved-lemon tartare sauce.',
        plate='Crab cakes made with brown and white Dorset crab meat, herbs and a dry mashed-potato base. Served with preserved-lemon tartare sauce and a herb salad.',
        making='Dry mashed potato is used as the binding base.',
        terms=['Brown and white crab meat', 'Tartare sauce', 'Preserved lemon'],
        wines=[('w001', 'Light, salty and very fresh: made for crab.'),
               ('w004', 'An aromatic Riesling with a touch of sweetness.')]),
    'artichoke': dict(section='starters', name='Roasted Jerusalem artichokes', short='Jerusalem artichokes',
        sell='Roasted Jerusalem artichokes in a walnut mole on black garlic purée, with Castelfranco leaves, artichoke crisps and sesame oil.',
        plate='Jerusalem artichokes, halved and roasted, dressed with walnut mole and served on a bed of black garlic purée. Mixed with Castelfranco lettuce and finished with artichoke crisps and a drizzle of sesame oil.',
        flag='The mole is made with walnuts and the salad is finished with sesame oil. The kitchen asks us to confirm the exact mole recipe with them.',
        terms=['Jerusalem artichoke', 'Mole', 'Black garlic', 'Castelfranco'],
        wines=[('w018', 'A textured Spanish white that the wine list suggests with artichokes.')]),
    'caesar': dict(section='starters', name='Bar Finch Caesar', short='Caesar',
        sell='Our chicken Caesar: brined chicken, romaine, focaccia croutons and a Caesar dressing finished with anchovy and Parmesan.',
        plate='Brined chicken with romaine lettuce and focaccia croutons, in Caesar dressing finished with anchovy and Parmesan.',
        flag='It comes with chicken, and the dressing is finished with anchovy.',
        terms=['Brine', 'Caesar dressing', 'Romaine'],
        wines=[('w007', 'Unoaked Chardonnay: fresh enough for the dressing.'),
               ('w076', 'The house Champagne is very good with chicken.')]),
    'souffle': dict(section='starters', name='Twice-baked soufflé – aged Parmesan, winter truffle', short='Parmesan soufflé',
        sell='A twice-baked Parmesan soufflé with fresh truffle, finished with a Parmesan and truffle sauce.',
        plate='A roux-based soufflé mixed with Parmesan and fresh truffle, finished with a béchamel-style sauce with freshly grated Parmesan and truffle.',
        making='The base is a roux: equal parts flour and butter. Twice-baked means it is cooked once, then baked again for service.',
        terms=['Soufflé', 'Roux', 'Béchamel', 'Truffle'],
        wines=[('w076', 'The house Champagne: rich and toasty with cheese.'),
               ('w015', 'A crisp white Burgundy.')]),
}
