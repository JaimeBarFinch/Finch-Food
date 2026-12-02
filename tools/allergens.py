# The allergen record for every dish. THIS FILE IS SAFETY-CRITICAL.
#
# Rules:
#   - Copy allergens only from the kitchen's own document. Never work them out from a recipe,
#     and never fill a gap with a guess.
#   - `raw` is the kitchen's wording, word for word.
#   - `contains` = allergens the kitchen states plainly.
#   - `maybe`    = allergens the kitchen marks as "likely", "may apply" or "tbc".
#   - `open=True` = the kitchen has not confirmed the full list for this dish ("confirm with kitchen",
#     "confirm full current matrix", or no allergen line at all). The app then shows EVERY allergen
#     that is not in `contains` as "not confirmed" for that dish.
#   - `no` = allergens the kitchen has said in writing are NOT in the dish, where an earlier document listed them.
#     Quote the kitchen's words in `raw`. Never add to `no` on anyone else's say-so.
#   - `none=True` = the kitchen has said the dish has none of the 14 allergens. Quote them in `raw`.
#   - The build checks `raw` against `contains` + `maybe` + `no`, so they cannot drift apart.
#
# Allergen keys (the 14 UK allergens):
#   celery gluten crustaceans eggs fish lupin milk molluscs mustard nuts peanuts sesame soya sulphites

# Allergen lists come from the Food Bible PDF (November 2026), then from the answers Bar Finch gave on
# 10 November and 2 December 2026 (marked in each `raw`). A dish with no answer yet is open=True.
SOURCE = 'Bar Finch Food Bible'
SOURCE_DATE = 'November 2026'

A = {
    # ---- new on the 2 December 2026 menu
    'olives': dict(raw='Sulphites. (Given by Bar Finch on 2 December 2026.)',
        contains=['sulphites']),
    'salmon': dict(raw='Fish, Sulphites. (Given by Bar Finch on 2 December 2026.)',
        contains=['fish', 'sulphites']),
    'soup': dict(raw='', contains=[], open=True),   # on the 2 December 2026 menu; no allergen list given yet
    'carpaccio': dict(raw='Mustard, Sulphites. (Given by Bar Finch on 2 December 2026.)',
        contains=['mustard', 'sulphites']),
    'steamers': dict(raw='Milk, Sulphites. (Given by Bar Finch on 2 December 2026.)',
        contains=['milk', 'sulphites']),
    'halflobster': dict(raw='Milk. (Given by Bar Finch on 2 December 2026.)',
        contains=['milk']),
    'pasta': dict(raw='', contains=[], open=True),   # on the 2 December 2026 menu; no allergen list given yet
    'turkeypie': dict(raw='Gluten, Milk, Mustard, Tree nuts, Sulphites. (Given by Bar Finch on 2 December 2026.)',
        contains=['gluten', 'milk', 'mustard', 'nuts', 'sulphites']),
    'catch': dict(raw='', contains=[], open=True),   # on the 2 December 2026 menu; no allergen list given yet
    'pigs': dict(raw='Sulphites. (Given by Bar Finch on 2 December 2026.)',
        contains=['sulphites']),
    'salsaverde': dict(raw='Mustard, Sulphites. (Given by Bar Finch on 2 December 2026.)',
        contains=['mustard', 'sulphites']),
    'tartetatin': dict(raw='Gluten, Milk, Sulphites. (Given by Bar Finch on 2 December 2026.)',
        contains=['gluten', 'milk', 'sulphites']),
    'icecream': dict(raw='Milk, Sulphites. (Given by Bar Finch on 2 December 2026.)',
        contains=['milk', 'sulphites']),
    # ---- bar snacks
    'caviar': dict(raw='Fish & Gluten, and Dairy. (Given by Bar Finch on 10 November 2026.)',
        contains=['fish', 'gluten', 'milk']),
    # ---- starters
    'reuben': dict(raw='Milk/dairy, sulphites, gluten, egg, mustard.',
                   contains=['milk', 'sulphites', 'gluten', 'eggs', 'mustard']),
    'crabcakes': dict(raw='Shellfish/crustaceans, egg, mustard, milk and gluten.',
                      contains=['crustaceans', 'eggs', 'mustard', 'milk', 'gluten']),
    'artichoke': dict(raw='Tree Nuts, Sesame, Dairy, Gluten, Sulphites. (Given by Bar Finch on 10 November 2026.)',
        contains=['nuts', 'sesame', 'milk', 'gluten', 'sulphites']),
    'souffle': dict(raw='Milk, gluten, eggs. (Given by Bar Finch on 10 November 2026.)',
        contains=['milk', 'gluten', 'eggs']),
    'caesar': dict(raw='Fish, milk, egg, mustard, gluten, sulphites.',
                   contains=['fish', 'milk', 'eggs', 'mustard', 'gluten', 'sulphites']),
    # ---- mains
    'hamburger': dict(raw='Gluten, milk, mustard, egg; sulphites. The kitchen\'s later description sheet says: DOES NOT CONTAIN EGG.',
                      contains=['gluten', 'milk', 'mustard', 'sulphites'], no=['eggs']),
    'steakfrites': dict(raw='Sulphites, Dairy. (Given by Bar Finch on 10 November 2026.)',
        contains=['sulphites', 'milk']),
    'piccata': dict(raw='Milk and sulphites.',
                    contains=['milk', 'sulphites']),
    'schnitzel': dict(raw='Gluten, Egg, Soya. (Given by Bar Finch on 10 November 2026.)',
        contains=['gluten', 'eggs', 'soya']),
    'fries': dict(raw='Sulphites. (Given by Bar Finch on 10 November 2026.)',
        contains=['sulphites']),
    'sweetheart': dict(raw='Nothing. (Given by Bar Finch on 10 November 2026.)',
        contains=[], none=True),
    'mixedleaf': dict(raw='Mustard, Sulphites. (Given by Bar Finch on 10 November 2026.)',
        contains=['mustard', 'sulphites']),
    'mash': dict(raw='Milk',
                 contains=['milk']),
    'greensbeans': dict(raw='Milk.',
                        contains=['milk']),
    # ---- sauces
    'bearnaise': dict(raw='Egg, milk, sulphites.',
                      contains=['eggs', 'milk', 'sulphites']),
    'peppercorn': dict(raw='Sulphites',
                       contains=['sulphites']),
    'tiramisu': dict(raw='Milk, egg, gluten, sulphites',
                     contains=['milk', 'eggs', 'gluten', 'sulphites']),
    'cremoso': dict(raw='Milk, Eggs.',
                    contains=['milk', 'eggs']),
    'beignet': dict(raw='Gluten, egg, milk. (Given by Bar Finch on 10 November 2026.)',
        contains=['gluten', 'eggs', 'milk']),
}

# Questions for the kitchen. The build stops if a dish's own text names an ingredient that points to an
# allergen its record does not list (butter without milk, soy without soya, a side dish's allergens ...).
# We do NOT fix the record ourselves. Each open question is written here; the app then shows that
# allergen as "not confirmed" on the dish until the kitchen answers. When the kitchen answers:
#   - if the allergen applies, add it to `contains` above and delete the question;
#   - if it does not, keep the question's line but start the note with 'KITCHEN CONFIRMED NO:' and the date.
QUERIES = {
    'olives': [
        ('nuts', 'The menu calls the dish “Olives & nuts”, and the list given on 2 December 2026 does not mention nuts.'),
    ],
    'steamers': [
        ('molluscs', 'The dish is clams, and the list given on 2 December 2026 does not mention molluscs.'),
    ],
    'halflobster': [
        ('crustaceans', 'The dish is lobster, and the list given on 2 December 2026 does not mention crustaceans.'),
        ('sulphites', 'Served with fries, and the fries entry lists sulphites.'),
    ],
    'pasta': [
        ('gluten', 'The dish is pasta.'),
    ],
    'catch': [
        ('fish', 'The dish is the fish of the day.'),
    ],
    'steakfrites': [
        ('eggs', 'KITCHEN CONFIRMED NO (10 November 2026): mayonnaise is an extra on request, not part of the dish.'),
    ],
    'fries': [
        ('eggs', 'KITCHEN CONFIRMED NO (10 November 2026): mayonnaise is an extra, not part of the dish.'),
    ],
}
