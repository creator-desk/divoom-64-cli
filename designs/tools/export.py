"""Copy finished designs into the repository.

    python3 designs/tools/export.py [--from DIR] [--at HH:MM] [slug ...]

DIR holds one folder per design, as the generators write them (default:
the generators' output folder, $PIXOO_DESIGNS or designs/build; see
paths.py): <slug>/scene.json and meta.json for the face, and
<slug>/art/scene.json and meta.json for the art version. A design is
exported once it is marked finished: <slug>/FINAL, or <slug>/art/FINAL for a
seasonal scene whose face is already built in.

For each design this writes, relative to the repository root:

- src/render/scenes/<template>.json and <template>-art.json, minified, so
  `pixoo show @<template>` and `@<template>-art` work from the binary. A
  `start` in meta.json makes the exported loop open on that frame;
- designs/gallery/<template>.gif and <template>-art.gif, 4x previews, the
  face with the panel's clock drawn as at --at (default 10:08);
- designs/catalogue.json, every design with its title, description,
  collection, gallery category and files, which the site and
  `pixoo --profile <NAME> publish-design` read;
- designs/README.md, the gallery page, made from the catalogue and
  designs/playlists.json.

Needs `pixoo` on PATH, built from this checkout. Names given on the command
line limit the export to those designs; the catalogue always lists everything
exported so far, and a design whose art version is not finished in DIR keeps
the art it was last exported with.
"""
import argparse
import json
import re
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from paths import DESIGNS  # noqa: E402

ROOT = Path(__file__).resolve().parents[2]
SCENES = ROOT / "src/render/scenes"
GALLERY = ROOT / "designs/gallery"
CATALOGUE = ROOT / "designs/catalogue.json"
PLAYLISTS = ROOT / "designs/playlists.json"

COLLECTIONS = [
    ("hearth", "By the fire", "The hearth the library began with, and the room around it: all year, and dressed for Christmas."),
    ("seasons", "Seasons", "One for each season of the year."),
    ("holidays", "Holidays", "Holidays through the year."),
    ("coasts", "Coasts", "Beaches, cliffs and shores, from the tropics to Antarctica."),
    ("mountains", "Mountains", "Peaks, lakes and canyons."),
    ("countryside", "Countryside", "Hills, fields and farms."),
    ("forests", "Forests and rivers", "Woods, streams and wetlands."),
    ("water", "Water and hills", "Reefs, waterfalls, lakes and bays."),
    ("places", "Deserts and places", "Deserts, savanna and famous places."),
    ("night", "Night", "Stars, moonlight, city lights and a quiet garden."),
    ("winter-nights", "Winter Nights", "Snowy nights and the holidays from the solstice to New Year's Day."),
    ("coffee-bar", "Coffee Bar", "The café counter and its cups: an espresso pull, latte art, matcha and ube, and coffee brewed round the world."),
    ("film-after-dark", "Film: After Dark", "Film genres at night: noir, the heist, the mystery train, the spy, the haunted house, the drive-in, the gothic castle, the laboratory and the speakeasy."),
    ("games-arcade-night", "Games: Arcade Night", "An arcade after closing, and a game of our own for each arcade genre."),
    ("brioche", "Brioche", "The loaf in the Brioche Pixels picture, fresh out of the oven."),
    ("lanterns-and-hearts", "Lanterns and Hearts", "The February holidays: Lunar New Year, Groundhog Day, the start of Ramadan, Mardi Gras and Valentine's, by lantern light."),
    ("cities-after-dark", "Cities after Dark", "Cities at dusk and night, lit by windows, street lamps and shop signs."),
    ("music-late-night-radio", "Music I: Late Night Radio",
     "Music genres late at night, each scene lit by its own music."),
    ("artists-floating-world", "Artists I: The Floating World",
     "Japanese woodblock prints by Hokusai, Hiroshige and Yoshida, redrawn at 64 pixels, each with a little motion of its own."),
    ("days-to-mark", "Days to Mark", "Days worth marking through the year, each with a scene of its own."),
    ("film-frontier", "Film II: Frontier and Adventure",
     "Adventure film genres, each a scene of our own: the western, the cattle drive, the sea battle, jungle ruins, the duel, the mountain temple, the caravan, the road movie, the siege, the longship and the treasure map."),
    ("wild-places", "Wild Places", "The world's most striking natural places, drawn from their shapes and light."),
    ("spring-arrives", "Spring Arrives", "March in fresh spring light, from the last snow to the first green."),
    ("games-quests", "Games II: Quests", "Games of quests and quiet work, each a game of our own: the starting village, the dungeon, the boss battle, the farm, the fishing pier, the adventure, the tower defense, the cave, the quest board, the city and the survival camp."),
    ("music-stage-street", "Music II: Stage and Street",
     "Music genres played outdoors and on small stages, from golden hour to early night."),
    ("artists-colour-light", "Artists II: Colour and Light",
     "Modern paintings from Monet to Kandinsky, reinterpreted at 64 pixels, each with a little motion of its own."),
    ("film-out-there", "Film III: Out There", "Science-fiction film genres, each a scene of our own."),
    ("summer-postcards", "Summer Postcards", "Summer towns and shores, one picture each, like the card you would send home."),
    ("winter-postcards", "Winter Postcards",
     "Mountains, cities and wild country under snow, one picture each, like the card you would send home."),
    ("games-summer", "Games III: Summer Games", "Outdoor and arcade games in summer light, each a game of our own."),
    ("summer-begins", "Summer Begins", "The first week of summer, one small happy moment in each picture."),
    ("alaska", "Alaska", "Alaska, mostly in midsummer: water, mountains, forest and wildlife in long, low light."),
    ("music-summer-festival", "Music III: Summer Festival",
     "Music genres at summer festivals and street parties, from golden hour to a starry night."),
    ("artists-summer-light", "Artists III: Summer Light",
     "Paintings of summer light from Monet to Matisse, reinterpreted at 64 pixels, each with a little motion of its own."),
    ("islands", "Islands", "Famous islands in summer, one picture each, with a boat, a wave or a bird on the move."),
    ("hawaii", "Hawaii", "Hawaii in winter: whales, big surf, green cliffs and lava in late-afternoon gold."),
    ("quebec", "Québec",
     "Québec in deep winter: carnival, river ice and frozen falls in blue-white snow, pink-gold dusk and warm window light."),
    ("louisiana", "Louisiana",
     "Louisiana in carnival season: the French Quarter, the bayous and the river in warm gold fading to purple dusk."),
    ("yukon", "Yukon",
     "The Yukon in late winter: aurora nights, frozen rivers and the gold-rush towns in blue polar twilight and pink low sun."),
    ("colorado", "Colorado",
     "Colorado in late winter: snowy peaks, frozen canyons and mountain towns in deep blue, alpenglow pink and lamplight."),
    ("florida", "Florida",
     "Florida at the end of winter: clear springs, the Keys, the Everglades and the coast in turquoise, coral and gold."),
    ("arizona", "Arizona",
     "Arizona in early spring: desert flowers, red rock and deep canyons under gold light, violet dusk and dark starry skies."),
    ("utah", "Utah",
     "Utah as winter turns to spring: arches, spires and canyons of red rock, with the last snow under deep blue skies."),
    ("georgia", "Georgia",
     "Georgia in early spring: blossom, red clay, mountain water, black swamp and the Golden Isles in soft peach morning light."),
    ("texas", "Texas",
     "Texas in spring: bluebonnets, canyons, desert and the Gulf under big violet skies, from gold sunrise to starlit plains."),
    ("washington", "Washington",
     "Washington in spring: tulip fields, snowy volcanoes, ferries and mossy forest between the Pacific and the dry east."),
    ("virginia", "Virginia",
     "Virginia in April: bluebells and redbuds, the misty Blue Ridge, rocky rivers and the Chesapeake from dawn to lamplight."),
    ("tennessee", "Tennessee",
     "Tennessee in April: Smoky Mountain flowers and creeks, a cave lake, old cypress stumps, neon streets and the Mississippi."),
    ("kentucky", "Kentucky",
     "Kentucky at the turn of May: foals on bluegrass, stone fences, sandstone arches, a moonbow, and race day with mint juleps."),
    ("british-columbia", "British Columbia",
     "British Columbia in May: the Pacific shore, old forests, island meadows, and sandpipers by the thousand."),
    ("california", "California",
     "California in May: waterfalls in Yosemite, fog at the Golden Gate, jacarandas, and desert stars."),
    ("oregon", "Oregon",
     "Oregon in late May: waterfalls, painted hills, volcano lakes, and the wild river canyons."),
    ("oklahoma", "Oklahoma",
     "Oklahoma in late May: big storms, bison on the tallgrass prairie, red canyons, and ripening wheat."),
    ("new-york", "New York",
     "New York in early June: harbour mornings, stoops and fire escapes, gorges, lakes, and lighthouses."),
    ("newfoundland-labrador", "Newfoundland and Labrador",
     "Newfoundland and Labrador in June: icebergs, whales, seabird cliffs, and painted harbour towns."),
    ("nova-scotia", "Nova Scotia",
     "Nova Scotia in June: lupins, lighthouses, the Bay of Fundy's great tides, and lobster by the sea."),
    ("south-dakota", "South Dakota",
     "South Dakota in June: striped badlands, bison on the prairie, granite needles and a sky full of stars."),
    ("wyoming", "Wyoming",
     "Wyoming at midsummer: the Tetons, Yellowstone's colours, wild horses and high meadows."),
    ("manitoba", "Manitoba",
     "Manitoba in July: belugas at Churchill, canola to the horizon, a prairie storm and long evenings."),
    ("maine", "Maine",
     "Maine in July: loons at night, lobster boats and a windjammer, the rocky coast, Acadia and Katahdin."),
    ("prince-edward-island", "Prince Edward Island",
     "Prince Edward Island in July: red cliffs and red clay roads, Charlottetown, potato fields, mussels and a glowing bay."),
    ("michigan", "Michigan",
     "Michigan in July: dunes and lake piers, cherry orchards, Mackinac's carriages, Pictured Rocks and Detroit at night."),
    ("montana", "Montana",
     "Montana in August: Glacier's road, goats and lakes, the badlands, Butte's headframes, a fire lookout and big-sky hay."),
    ("alberta", "Alberta",
     "Alberta in August: the Icefields Parkway, Moraine Lake, elk, prairie storms, grain elevators and dinosaurs."),
    ("nunavut", "Nunavut",
     "Nunavut in August: narwhals, tundra flowers, bright northern towns and ice that never quite leaves."),
    ("minnesota", "Minnesota",
     "Minnesota in late August: canoe country, a cliff lighthouse, wild rice, the fair and calling loons."),
    ("northwest-territories", "Northwest Territories",
     "The Northwest Territories in late summer: pingos, canyons, caribou, houseboats and long auroras."),
    ("film-summer-matinee", "Film IV: Summer Matinee",
     "Summer film genres, each a scene of our own: beach party, storm chasers, the big game, the musical."),
    ("underwater", "Below the Surface",
     "Life below the surface, scenes of our own: jellyfish, black smokers, wrecks, sharks, ice and reefs."),
    ("games-game-night", "Games IV: Game Night",
     "Games at the table, each a scene of our own: cards, mahjong, pool, backgammon, dominoes, go, chess."),
    ("saskatchewan", "Saskatchewan",
     "Saskatchewan in September: grain trains, badlands, dunes, elk, cranes, bridges and the harvest moon."),
    ("idaho", "Idaho",
     "Idaho in late September: the Sawtooths, lava fields, sheep, canyons, hot springs and the harvest."),
    ("ontario", "Ontario",
     "Ontario at the turn of October: red maples, white hills, canal locks, waterfalls and a streetcar in the rain."),
    ("solar-system", "The Solar System",
     "The Sun and its worlds, scenes of our own: a prominence, Venus, a blue Martian sunset, storms, rings and comets."),
    ("vermont", "Vermont",
     "Vermont in mid-October: maples on back roads, covered bridges, first snow, a lake ferry, granite and wool."),
    ("new-mexico", "New Mexico",
     "New Mexico in October: balloons at dusk, chile ristras, white dunes, a basalt gorge, a vast cavern and red cliffs."),
    ("massachusetts", "Massachusetts",
     "Massachusetts in October: Salem at Halloween, gaslit Boston, rowers at dawn, a whale, red shacks and dune shacks."),
    ("south-carolina", "South Carolina",
     "South Carolina in November: pastel houses, golden cypress, oysters on the fire and a bridge over the falls."),
    ("galaxies", "Galaxies and Nebulae",
     "Real objects far beyond the Solar System, scenes of our own: spirals, star nurseries, a glowing ring and a black hole."),
    ("united-kingdom", "United Kingdom",
     "The United Kingdom in January: frosty stone, a steam train on a viaduct, Tower Bridge at dawn and seals on a sandbar."),
    ("arkansas", "Arkansas",
     "Arkansas in November: copper oaks over a river bluff, mallards in flooded timber, a mill wheel and elk in the mist."),
    ("japan", "Japan",
     "Japan in spring: a white castle in blossom, bowing deer, a train through yellow fields and snow monkeys in a hot pool."),
    ("alabama", "Alabama",
     "Alabama in November: sunset over Mobile Bay, a pecan harvest, an old furnace at dusk and dolphins in a pass."),
    ("germany", "Germany",
     "Germany in late winter: a castle in the Rhine, a steam train in snow, torches in an icy gorge and a Carnival float."),
    ("pennsylvania", "Pennsylvania",
     "Pennsylvania in December: a white gorge, an old brick alley, boathouses in lights, warm pretzels and eagles on the ice."),
    ("illinois", "Illinois",
     "Illinois in December: sea smoke on the lake, palms under glass, a great station hall and eagles on a cold river."),
    ("new-hampshire", "New Hampshire",
     "New Hampshire in December: rime on a summit, surfers in the snow, a steam train climbing and a snowy owl on its post."),
    ("north-dakota", "North Dakota",
     "North Dakota in January: wild horses in the snow, sun dogs over a farm, a night of curling and mountains of beets."),
    ("australia", "Australia",
     "Australia in January: kangaroos on a white beach, a road train at dusk, penguins coming home and country cricket."),
    ("iowa", "Iowa",
     "Iowa in February: a sandwich wider than its bun, piglets in the straw, a full snow moon and glass skywalks."),
    ("wisconsin", "Wisconsin",
     "Wisconsin in January: iceboats on the lake, pond hockey, a Friday fish fry and blue ice caves."),
    ("italy", "Italy",
     "Italy in May: stone cone roofs, pasta made in the street, a volcano throwing sparks and a wood-fired pizza oven."),
    ("nevada", "Nevada",
     "Nevada in December: red rock waves, ancient pines in the snow, a Basque supper and a diner on a lonely highway."),
    ("spain", "Spain",
     "Spain in February: almond blossom, storks on old towers, a snowy volcano above the clouds and churros at breakfast."),
    ("france", "France",
     "France in winter: flamingos in the Camargue, a storm at the lighthouse, pancakes and yellow mimosa above the bay."),
    ("mexico", "Mexico",
     "Mexico in early spring: grey whales, purple jacarandas, butterflies in the firs and flower boats on old canals."),
    ("mississippi", "Mississippi",
     "Mississippi in late winter: a juke joint at night, hot tamales, camellias in bloom and an island of white sand."),
    ("netherlands", "Netherlands",
     "The Netherlands in spring: orange boats on a canal, striped tulip fields, waiting cyclists and a walk over the sea floor."),
    ("ohio", "Ohio",
     "Ohio at the first thaw: a cave waterfall, salamanders crossing a road, sap by sled and herons high in bare trees."),
    ("nebraska", "Nebraska",
     "Nebraska in March: cranes waking on the Platte, a calf warming up in a pickup, and tulips and a saxophone in the rain."),
    ("thailand", "Thailand",
     "Thailand in the hot season: a water festival, a market that folds up for the train, and raft houses on a misty lake."),
    ("north-carolina", "North Carolina",
     "North Carolina in early spring: a first flight on the dunes, a kiln fired by night and a river seen from behind."),
    ("maryland", "Maryland",
     "Maryland in early May: a house on iron legs in the bay, scrubbed white steps and the first ride of the year."),
    ("missouri", "Missouri",
     "Missouri in April: dogwood by a clear river, fountains switched on and a bird that calls four hundred times."),
    ("morocco", "Morocco",
     "Morocco in May: roses picked before the sun, blue boats, a shared oven and birds halfway to Europe."),
    ("indiana", "Indiana",
     "Indiana in May: a tree on a tower, a round barn, a wheel that leaves and a ball made of coats of paint."),
    ("delaware", "Delaware",
     "Delaware as the summer begins: horseshoe crabs, tea from a steam car and an umbrella that leaves."),
]

MEMBERS = {
    "hearth": ["hearth", "hearth-christmas", "fireplace"],
    "seasons": ["spring", "summer", "autumn", "winter"],
    "holidays": ["new-year", "valentines", "st-patricks", "easter", "fourth-of-july", "halloween",
                 "thanksgiving"],
    "coasts": ["tropical-beach", "oregon-coast", "new-england-shore", "caribbean-lagoon", "pier-sunset",
               "antarctic-icebergs", "tide-pools", "big-sur-cliffs"],
    "mountains": ["alpine-lake", "rocky-mountains", "alpine-meadow", "mount-fuji", "himalayan-flags",
                  "volcano-island", "grand-canyon"],
    "countryside": ["tuscan-hills", "english-countryside", "cliffs-of-moher", "scottish-highlands",
                    "lavender-fields", "dutch-tulip-fields", "prairie-farm"],
    "forests": ["redwood-forest", "covered-bridge", "bamboo-grove", "rainforest-waterfall", "lake-cabin",
                "bayou-evening", "marsh-sunrise"],
    "water": ["coral-reef", "kelp-otter", "icelandic-waterfall", "rice-terraces", "rainy-lake",
              "rolling-hills", "glacier-bay"],
    "places": ["sonoran-desert", "monument-valley", "savanna-sunset", "desert-dunes", "santorini",
               "venice-canal", "hot-air-balloons"],
    "night": ["northern-lights", "desert-night", "moonlit-sea", "firefly-meadow", "city-lights", "koi-pond",
              "mountain-village"],
    "winter-nights": ["winter-solstice", "snow-globe", "gingerbread-house", "christmas-eve-sleigh",
                      "christmas-morning", "kwanzaa-kinara", "quebec-winter", "skating-pond", "sledding-hill",
                      "cocoa-window", "new-year-countdown", "first-sunrise"],
    "coffee-bar": ["espresso-pull", "latte-art", "matcha-latte", "ube-latte", "latte-heart", "latte-rosetta",
                   "latte-swan", "latte-teddy", "latte-tulip", "moka-pot", "pour-over", "phin-drip", "turkish-coffee",
                   "cafe-counter", "affogato", "cold-brew", "whipped-coffee", "chai-latte"],
    "film-after-dark": ["noir-office", "noir-alley", "heist-vault", "night-train-mystery", "spy-rooftop",
                        "house-on-the-hill", "drive-in", "gothic-castle", "mad-lab", "speakeasy",
                        "stakeout"],
    "games-arcade-night": ["arcade-after-hours", "platformer-fox", "star-shooter", "brick-breaker", "pinball-table",
                           "hedge-maze-chase", "street-brawler", "top-down-racer", "dance-pad", "claw-machine",
                           "high-score"],
    "brioche": ["hello-brioche"],
    "lanterns-and-hearts": ["lantern-street", "groundhog-day", "lion-dance", "red-envelopes", "firecracker-gate",
                            "year-of-the-goat", "ramadan-lanterns", "mardi-gras-parade", "love-letters",
                            "penguin-pebble", "valentine-window"],
    "cities-after-dark": ["tokyo-side-street", "harbour-lights", "water-towers", "canal-houses", "lisbon-tram",
                          "lantern-river", "night-market", "havana-seawall", "bosphorus-ferry", "bay-cable-car",
                          "paris-rooftops", "elevated-train"],
    "music-late-night-radio": ["synthwave-drive", "jazz-trio", "blues-porch", "rainy-day-beats", "disco-floor",
                               "vaporwave-mall", "karaoke-booth", "record-shop", "on-air", "piano-bar", "rooftop-sax"],
    "artists-floating-world": ["great-wave", "red-fuji", "plum-garden", "sudden-shower", "evening-snow",
                               "ryogoku-fireworks", "moon-pine", "kirifuri-falls", "ejiri-gust", "sailing-boats"],
    "days-to-mark": ["sled-dogs", "eid-moon", "pi-day", "glitch", "seder-table", "earth-day", "carp-streamers", "flowers-for-mom",
                     "sea-turtle", "poppy-field", "pride-parade", "juneteenth", "fathers-day",
                     "moon-landing", "eclipse-luxor", "bon-dance", "last-swim", "grandparents-kitchen",
                     "mid-autumn-moon"],
    "film-frontier": ["high-noon-street", "cattle-drive", "broadside", "jungle-ruins", "samurai-duel",
                      "mountain-temple", "caravan", "open-road", "castle-siege", "longship", "treasure-map"],
    "wild-places": ["patagonia-towers", "floating-pillars", "superbloom", "slot-canyon", "lofoten-village",
                    "limestone-bay", "baobab-avenue", "dead-valley", "geyser-basin", "giant-tortoise",
                    "salt-flat-mirror", "victoria-falls", "stone-forest", "cenote-light"],
    "spring-arrives": ["sugar-shack", "cherry-blossom-river", "kite-day", "pub-session", "spring-lambs", "robin-nest",
                       "nowruz-table", "spring-equinox", "holi-colours", "spring-shower", "first-planting",
                       "egg-hunt"],
    "games-quests": ["starting-village", "dungeon-corridor", "boss-battle", "farm-life", "fishing-pier",
                     "adventure-room", "tower-defense", "cave-explorer", "quest-board", "city-builder",
                     "survival-camp"],
    "music-stage-street": ["garage-band", "honky-tonk", "beach-sound-system", "surf-rock", "block-party",
                           "marching-band", "bluegrass-porch", "mariachi-plaza", "steel-pan", "subway-busker",
                           "basement-show"],
    "artists-colour-light": ["starry-night", "castle-and-sun", "sunflowers", "water-lily-bridge",
                             "impression-sunrise", "grande-jatte", "the-kiss", "the-scream", "mondrian-red-plane",
                             "several-circles", "cafe-terrace"],
    "film-out-there": ["space-station", "voyage-to-the-moon", "rocket-launch", "saucers-main-street", "harbour-monster",
                       "robot-in-the-rain", "neon-megacity", "time-machine", "three-moons", "deep-sea-base",
                       "asteroid-miners"],
    "summer-postcards": ["boardwalk", "lighthouse-fog", "five-villages", "narrowboats", "overwater-huts",
                         "steep-street", "blue-town", "colourful-harbour", "walled-city", "cliff-waterfall",
                         "island-windmills", "midnight-sun"],
    "winter-postcards": ["alpine-viaduct", "frozen-falls", "kyoto-snow", "prague-snow", "edinburgh-snow", "park-in-snow",
                         "lapland-reindeer", "pines-at-dawn", "dancing-cranes", "ice-lantern-city",
                         "granite-valley-winter"],
    "games-summer": ["kart-race", "beach-volleyball", "surf-game", "skate-park", "mini-golf", "penalty-kick",
                     "endless-runner", "gem-match", "stealth-mission", "biplane-loop", "speedboat-slalom"],
    "summer-begins": ["midsummer", "ice-cream-truck", "lemonade-stand", "campfire-night", "pool-day", "summer-storm"],
    "alaska": ["salmon-falls", "floatplane", "moose-fireweed", "bald-eagle", "puffins", "humpback-breach",
               "ice-cave", "caribou-crossing", "inlet-train", "stilt-town", "fishing-fleet", "great-peak",
               "orca-pod", "braided-river", "musk-oxen", "gold-rush-street", "glacier-calving"],
    "music-summer-festival": ["festival-main-stage", "symphony-under-stars", "salsa-street", "taiko-drums",
                              "flamenco-courtyard", "seaside-bandstand", "rooftop-dj", "folk-festival",
                              "gamelan"],
    "artists-summer-light": ["woman-with-parasol", "sorolla-seashore", "boating-party", "breezing-up",
                             "wheatfield-cypresses", "open-window-collioure", "klimt-farm-garden",
                             "monet-water-lilies", "monet-poppies"],
    "islands": ["blue-grotto", "mont-saint-michel", "burano"],
    "hawaii": ["humpback-maui", "haleakala-sunrise", "road-to-hana", "napali-coast", "waimea-canyon",
               "hanalei-taro", "north-shore-surf", "diamond-head-sunset", "hanauma-bay", "rainbow-falls",
               "punaluu-turtles", "manta-night", "kilauea-lava", "lava-ocean-entry"],
    "quebec": ["dufferin-slide", "petit-champlain", "carnaval-ice-palace", "ice-canoe-race", "levis-ferry",
               "montmorency-falls", "ile-dorleans", "ice-hotel", "saguenay-ice-fishing", "laurentian-cabin",
               "charlevoix-train", "beaver-lake-skate", "old-montreal-snow", "harp-seal-ice"],
    "louisiana": ["french-quarter-rain", "king-cake", "jackson-square", "beignets", "st-charles-streetcar",
                  "shotgun-houses", "riverboat-dusk", "crawfish-boil", "cajun-dance-hall", "atchafalaya-houseboat",
                  "evangeline-oak", "spoonbills", "grand-isle-pelicans", "causeway-fog"],
    "yukon": ["aurora-tent", "dawson-ice-fog", "klondike-sternwheeler", "miles-canyon", "kluane-dall-sheep",
              "yukon-river-ice", "emerald-lake-ice", "kaskawulsh-ski-plane", "carcross-dunes", "hot-springs-frost",
              "dempster-highway", "tagish-ice-fishing", "wood-bison"],
    "colorado": ["hanging-lake", "snowplow-pass", "ouray-ice", "telluride-gondola", "aspen-snow", "pronghorn-plains",
                 "maroon-bells-snow", "garden-of-the-gods", "great-sand-dunes", "animas-steam-train",
                 "mesa-verde-snow", "sandhill-cranes", "black-canyon", "denver-dusk"],
    "florida": ["cape-launch", "emerald-coast-dunes", "st-augustine-fort", "art-deco-night", "key-west-sunset",
                "everglades-airboat", "little-havana", "orange-blossom", "sanibel-shells", "dry-tortugas",
                "seven-mile-bridge", "manatee-spring", "ichetucknee-springs", "mangrove-tunnel"],
    "arizona": ["flagstaff-dark-sky", "route-66-neon", "grand-canyon-snow", "superbloom-saguaro", "salt-river-horses",
                "cathedral-rock", "organ-pipe", "javelinas", "horseshoe-bend", "chiricahua-hoodoos",
                "vermilion-cliffs", "petrified-forest", "jerome-hillside", "lake-powell"],
    "utah": ["zion-narrows", "goblin-valley", "fisher-towers", "delicate-arch-snow", "coral-pink-dunes",
             "wasatch-powder", "bonneville-avocets", "antelope-island-bison", "capitol-reef-blossom",
             "mesa-arch-sunrise", "bryce-hoodoos-snow", "flaming-gorge", "natural-bridges-stars", "dead-horse-point"],
    "georgia": ["okefenokee-canoe", "tallulah-gorge", "peach-blossom-orchard", "macon-cherry-blossoms",
                "golden-isles-marsh", "atlanta-dogwoods", "amicalola-falls", "chattooga-raft", "vidalia-fields",
                "providence-canyon", "cumberland-horses", "jekyll-driftwood", "tybee-lighthouse", "savannah-azaleas"],
    "texas": ["guadalupe-peak", "balmorhea-pool", "galveston-shrimp-boats", "austin-bats", "stock-tank-windmill",
              "wind-farm-sunset", "palo-duro-canyon", "terlingua-ghost-town", "bluebonnets-hill-country",
              "marfa-lights", "chisos-window", "brisket-smoker", "san-antonio-river-walk", "santa-elena-canyon"],
    "washington": ["seattle-ferry", "seattle-houseboats", "chelan-orchards", "lime-kiln-lighthouse",
                   "mount-st-helens", "dry-falls", "ruby-beach", "fish-market-stall", "palouse-hills",
                   "skagit-tulips", "mount-rainier-dawn", "diablo-lake", "deception-pass", "hoh-rainforest"],
    "virginia": ["great-dismal-swamp", "virginia-bluebells", "norfolk-tugs", "skyline-drive", "tangier-island",
                 "great-falls-potomac", "virginia-vineyard", "mabry-mill", "alexandria-dusk", "richmond-rapids",
                 "chesapeake-oyster-boat", "chincoteague-ponies", "old-rag-summit", "cape-henry-lighthouse"],
    "tennessee": ["memphis-bridge", "fall-creek-falls", "quilt-porch", "hot-chicken", "chattanooga-incline",
                  "walking-horses", "roan-mountain-balds", "reelfoot-lake", "smokies-wildflowers", "cades-cove",
                  "roaring-fork", "underground-lake", "nashville-neon", "recording-studio"],
    "kentucky": ["bourbon-barrels", "burgoo-kettle", "cumberland-falls-moonbow", "louisville-footbridge",
                 "mammoth-cave", "stone-fence-lane", "lake-cumberland", "hat-shop-window", "black-barn",
                 "cumberland-gap", "mint-julep", "race-day", "red-river-gorge", "bluegrass-foals"],
    "british-columbia": ["stanley-park-seawall", "grizzly-estuary", "okanagan-vineyard", "tofino-surf",
                 "sandpiper-flock", "camas-meadow", "haida-gwaii-beach", "gulf-islands-ferry",
                 "lynn-canyon-bridge", "howe-sound", "helmcken-falls", "cathedral-grove", "vancouver-dusk",
                 "victoria-harbour"],
    "california": ["taco-truck", "joshua-tree-stars", "emerald-bay-tahoe", "channel-islands-fox",
                 "yosemite-falls-spring", "venice-canals-california", "la-jolla-cove",
                 "san-francisco-rowhouses", "golden-gate-fog", "mono-lake-tufa", "monterey-harbour",
                 "jacaranda-street", "mount-whitney-dawn", "sequoia-giants"],
    "oregon": ["painted-hills", "smith-rock-climbers", "oregon-dunes-dusk", "steens-wild-horses",
                 "bridge-lift", "mount-hood-orchards", "wallowa-lake", "crater-lake-snow", "gorge-wildflowers",
                 "rogue-river-drift", "multnomah-falls", "portland-roses", "food-cart-pod", "yaquina-head-light"],
    "oklahoma": ["black-mesa-stars", "tulsa-deco", "rodeo-dusk", "okc-canal-dusk", "natural-falls-hollow",
                 "red-dirt-road", "tallgrass-bison", "onion-burger-diner", "gloss-mountains",
                 "wichita-mountains-longhorns", "salt-plains-shorebirds", "supercell-horizon", "wheat-elevator",
                 "turner-falls"],
    "new-york": ["erie-canal-lock", "letchworth-gorge", "finger-lakes-sail", "hudson-lighthouse",
                 "adirondack-loons", "brooklyn-bridge-dawn", "montauk-light", "niagara-falls-boat",
                 "harbour-ferry-liberty", "fire-escape-garden", "watkins-glen", "brownstone-stoop",
                 "pizza-slice-window", "corner-store-cat"],
    "newfoundland-labrador": ["capelin-roll", "kitchen-party", "fishing-stage", "gros-morne-fjord", "elliston-puffins",
                 "tablelands", "battle-harbour", "jellybean-row", "trinity-harbour", "cape-spear-sunrise",
                 "iceberg-alley", "fogo-island-rocks", "cape-st-marys-gannets", "torngat-mountains"],
    "nova-scotia": ["lunenburg-waterfront", "lupin-road", "peggys-cove", "fundy-low-tide", "cabot-trail",
                 "burntcoat-flowerpots", "annapolis-orchards", "fiddle-ceilidh", "sable-island-horses",
                 "tidal-bore-rafts", "lobster-supper", "digby-scallop-boats", "halifax-ferry",
                 "kejimkujik-canoe"],
    "south-dakota": ["badlands-milky-way", "jewel-cave", "falls-of-the-big-sioux", "chislic-fair", "needles-tunnel",
                 "sylvan-lake", "missouri-river-bluffs", "spearfish-canyon", "glacial-lakes-grebes",
                 "badlands-sunrise", "prairie-barn-owls", "prairie-dog-town", "steam-train-hills",
                 "custer-bison-road"],
    "wyoming": ["moose-willow-pond", "wild-mustangs-red-desert", "fossil-butte", "lower-falls-yellowstone",
                 "grand-prismatic", "bighorn-waterfall-switchbacks", "lamar-valley-dawn", "snowy-range-flowers",
                 "thermopolis-terraces", "teton-meadow", "wind-river-alpine-lake", "devils-tower-dusk",
                 "snake-river-bend", "chuckwagon-supper"],
    "manitoba": ["prairie-thunderstorm", "winnipeg-forks-dusk", "riding-mountain-bison", "lake-winnipeg-beach",
                 "clover-honey", "hudson-bay-shore", "whiteshell-canoe", "churchill-belugas",
                 "delta-marsh-grebes", "perogy-supper", "old-pinawa-dam", "canola-horizon", "hecla-lighthouse",
                 "pisew-falls"],
    "maine": ["maine-loon-night", "lobster-shack-dusk", "tidal-cove-kayaks", "portland-head-surf",
                 "lobster-boat-dawn", "moosehead-moose-canoe", "windjammer-penobscot", "katahdin-evening",
                 "monhegan-cliffs", "stonington-harbour", "blueberry-barrens", "lake-dock-jump",
                 "acadia-cadillac-sunrise", "jordan-pond-carriage-road"],
    "prince-edward-island": ["strawberry-social", "charlottetown-rowhouses", "glowing-bay", "red-clay-road",
                 "potato-blossom-field", "greenwich-boardwalk", "red-cliffs-cavendish", "hay-bales-shore",
                 "mussel-kitchen", "oyster-tongers-bay", "victoria-by-the-sea", "north-cape-turbines",
                 "confederation-trail", "singing-sands"],
    "michigan": ["sleeping-dunes-overlook", "cherry-harvest", "mackinac-carriage-street", "grand-haven-pier",
                 "pictured-rocks-kayaks", "cruise-night", "detroit-riverfront-night", "torch-lake-sandbar",
                 "petoskey-stone-hunt", "keweenaw-copper-light", "isle-royale-moose", "tahquamenon-falls",
                 "straits-bridge-dusk", "crane-marsh-sunrise"],
    "montana": ["lookout-tower-stars", "butte-headframes", "going-to-the-sun", "makoshika-hoodoos",
                 "lake-mcdonald-stones", "flathead-cherry-stand", "logan-pass-goats", "county-dance-grange",
                 "grinnell-glacier-lake", "missouri-breaks-canoe", "big-sky-hay", "bison-range-mission",
                 "virginia-city-boardwalk", "blackfoot-fly-fishing"],
    "alberta": ["icefields-parkway", "moraine-lake-canoes", "jasper-elk-river", "perseid-campfire-prairie",
                 "sunflower-prairie-storm", "grain-elevator-row", "dinosaur-dig", "edmonton-river-valley",
                 "banff-hot-pool", "calgary-footbridge", "waterton-prairie-wind", "athabasca-glacier-toe",
                 "drumheller-hoodoos", "maligne-lake"],
    "nunavut": ["iqaluit-hillside", "polar-bear-shore-walk", "tundra-turning-red", "cotton-grass-tundra",
                 "floe-edge-walrus", "narwhal-sound", "cambridge-bay-first-aurora", "bylot-seabird-cliffs",
                 "arctic-char-drying", "arctic-football", "sealift-day", "ice-cap-flight", "auyuittuq-asgard",
                 "soper-river-falls"],
    "minnesota": ["split-rock-light", "voyageurs-houseboat-aurora", "fair-food-on-a-stick",
                 "boundary-waters-portage", "wild-rice-lake", "duluth-lift-bridge", "monarch-prairie",
                 "loon-family-lake", "gooseberry-cascade", "bluff-country-river", "butter-corn-stand",
                 "headwaters-stones", "minneapolis-stone-arch", "lake-cabin-screen-porch"],
    "northwest-territories": ["tuktoyaktuk-pingos", "smoking-hills", "bush-cabin-woodsmoke", "caribou-autumn-crossing",
                 "virginia-falls-nahanni", "inuvik-long-dusk", "yellowknife-houseboats-aurora",
                 "aurora-watch-fire", "cirque-climbers-tent", "mackenzie-delta-flight", "nahanni-first-canyon",
                 "great-slave-sail", "great-bear-trout", "alexandra-falls"],
    "film-summer-matinee": ["beach-party-movie", "storm-chasers", "bottom-of-the-ninth", "dojo-showdown", "the-lost-world",
                 "rooftop-hero", "big-number", "coast-chase", "rooftop-cinema", "sunken-treasure"],
    "underwater": ["twilight-zone", "black-smokers", "coral-spawning", "wreck-garden", "whale-shark-swim",
                 "under-the-ice", "jellyfish-drift", "sardine-run", "seagrass-meadow", "mangrove-nursery"],
    "games-game-night": ["game-night", "mahjong", "pool-hall", "backgammon", "dominoes", "go-board", "park-chess",
                 "jigsaw-puzzle", "bowling-alley", "pub-darts"],
    "saskatchewan": ["prairie-grain-train", "castle-butte", "athabasca-sand-dunes", "aspen-parkland-elk",
                 "crane-lake-dusk", "saskatoon-bridges", "harvest-moon-combines", "saskatoon-berry-pie",
                 "cypress-hills-lookout", "snow-geese-stubble", "small-town-rink", "salt-lake-float",
                 "churchill-river-canoes", "grasslands-bison-dawn"],
    "idaho": ["bruneau-dunes-stars", "trestle-bike-trail", "redfish-lake", "sheep-mountain-road",
                 "sawtooth-stanley-dawn", "potato-harvest", "craters-of-the-moon", "city-of-rocks",
                 "perrine-bridge-jump", "thousand-springs", "hells-canyon-boat", "silver-town-evening",
                 "creek-hot-spring", "boise-foothills-dusk"],
    "ontario": ["killarney-white-hills", "georgian-bay-grotto", "algonquin-canoe-maples", "ottawa-canal-locks",
                 "market-hall-morning", "agawa-canyon-train", "toronto-streetcar-rain", "island-ferry-skyline",
                 "sleeping-giant", "niagara-grape-harvest", "thousand-islands-cottage", "muskoka-steamer",
                 "kakabeka-falls", "superior-footbridge"],
    "solar-system": ["sun-prominence", "venus-surface", "mars-blue-sunset", "jupiter-storm", "saturn-rings",
                 "uranus-tilt", "neptune-triton", "europa-ice", "pluto-heart", "comet-tails"],
    "vermont": ["lake-champlain-ferry", "pumpkin-regatta", "mansfield-first-snow", "pancake-griddle",
                 "covered-bridge-brook", "holsteins-red-hill", "maple-dirt-road", "quechee-gorge",
                 "granite-quarry", "notch-road-boulders", "lake-willoughby", "wool-barn-spinning",
                 "cheese-cellar", "burlington-boardwalk"],
    "new-mexico": ["chile-ristras-adobe", "chile-roaster", "bosque-cottonwoods", "rio-grande-gorge",
                 "balloon-glow", "radio-telescopes", "white-sands-dusk", "bisti-badlands-eggs",
                 "carlsbad-big-room", "santa-fe-evening", "sandia-tram-sunset", "organ-mountains-yucca",
                 "ghost-ranch-cliffs", "valles-caldera-elk"],
    "massachusetts": ["charles-river-rowing", "berkshires-steam", "rockport-red-shack", "stellwagen-humpback",
                 "beacon-hill-gaslight", "chowder-galley", "salem-halloween-street", "cape-cod-dunes-shack",
                 "walden-pond-swimmer", "gloucester-fleet", "plum-island-swallows", "nantucket-cobbles",
                 "gingerbread-cottages", "north-end-bakery"],
    "south-carolina": ["rainbow-row-morning", "congaree-boardwalk", "oyster-roast", "falls-park-bridge",
                 "pawleys-porch-hammock", "sweetgrass-baskets", "shem-creek-dusk", "cape-romain-skimmers",
                 "harbour-bridge-dawn", "edisto-shark-teeth", "fishing-pier-dawn", "table-rock-autumn",
                 "jocassee-waterfall", "boiled-peanut-stand"],
    "galaxies": ["black-hole-glow", "whirlpool-galaxy", "andromeda-galaxy", "sombrero-galaxy", "ring-nebula",
                 "orion-nebula", "eagle-nebula-pillars", "antennae-galaxies", "home-galaxy", "crab-nebula"],
    "united-kingdom": ["cairngorm-reindeer", "giants-causeway", "cotswold-frost", "stonehenge-frost",
                 "ribblehead-steam", "tower-bridge-dawn", "aberystwyth-starlings", "chippy-seafront",
                 "tobermory-front", "whitby-harbour", "hadrians-wall", "st-michaels-mount", "blakeney-seals",
                 "eryri-ponies"],
    "arkansas": ["hawksbill-crag", "diamond-field-diggers", "flooded-timber-mallards", "buffalo-river-bluffs",
                 "boxley-elk-mist", "dulcimer-maker", "hot-springs-bathhouses", "cedar-falls-petit-jean",
                 "ouachita-sunrise-drive", "war-eagle-mill", "eureka-springs-steps", "catfish-supper",
                 "blanchard-caverns", "little-rock-bridges"],
    "japan": ["himeji-blossom", "nara-deer", "rapeseed-train", "kiso-post-town", "ueno-picnic",
                 "firefly-squid", "fukuoka-stalls", "sakurajima-ferry", "kenrokuen-pine", "yoshino-mountain",
                 "shimanami-bridges", "snow-monkey-pool", "ginzan-gaslight", "sweet-maker"],
    "alabama": ["eastern-shore-sunset", "pecan-harvest", "little-river-canyon", "walls-of-jericho",
                 "sloss-furnaces-dusk", "muscle-shoals-session", "bon-secour-pelicans", "orange-beach-dolphins",
                 "huntsville-overlook", "satsuma-grove", "pinhoti-ridge", "bayou-la-batre-boatyard",
                 "cheaha-tower", "guntersville-fog"],
    "germany": ["rose-monday", "rhine-castle", "bastei-fog", "brocken-steam", "partnach-torches",
                 "speicherstadt-dusk", "cuckoo-clock-bench", "hallig-storm-tide", "oberbaum-bridge",
                 "rothenburg-snow", "ruegen-chalk", "moselle-loop", "spreewald-punt", "koenigssee-echo"],
    "pennsylvania": ["pine-creek-gorge-snow", "elfreths-alley-snow", "cheesesteak-griddle", "boathouse-row-lights",
                 "duquesne-incline-snow", "lehigh-gorge-train", "kinzua-skywalk", "hex-sign-barns",
                 "ohiopyle-falls", "three-sisters-bridges", "water-gap-eagles", "rockville-bridge-snow",
                 "pretzel-bakery", "italian-market-fires"],
    "illinois": ["lakefront-sea-smoke", "galena-snow", "deep-dish-pizza", "chicago-river-snow",
                 "starved-rock-eagles", "garfield-conservatory", "union-station-hall", "hot-dog-stand",
                 "skyline-from-the-point", "lakefront-skiers", "frozen-harbour", "shawnee-bluffs",
                 "two-rivers-meet", "cultural-center-dome"],
    "new-hampshire": ["swift-river-ledges", "mount-washington-rime", "mountain-train-snow", "amoskeag-mills-snow",
                 "portsmouth-market-square", "monadnock-summit", "rye-winter-surf", "snowy-owl-marsh",
                 "winnipesaukee-overlook", "cathedral-ledge-view", "franconia-ridge-winter", "moose-alley-snow",
                 "presidential-alpenglow", "general-store-stove"],
    "north-dakota": ["ground-blizzard-plough", "winter-sunflowers", "wind-canyon-horses", "dike-sledding",
                 "curling-night", "knoephla-soup", "ice-house-perch", "cannonball-concretions", "sun-dogs-farm",
                 "sharptail-snow-roost", "lefse-griddle", "turtle-mountain-trail", "sugar-beet-piles",
                 "capitol-tower-snow"],
    "australia": ["kangaroo-beach", "road-train", "kakadu-storm", "cradle-mountain-wombat", "ocean-pool",
                 "penguin-parade", "harbour-bridge-ferry", "whitehaven-sandbars", "bathing-boxes",
                 "country-cricket", "murray-red-gums", "laneway-coffee", "opal-town", "daintree-cassowary"],
    "iowa": ["tenderloin-cafe", "small-town-gym", "piglets-straw", "snow-moon-farm", "des-moines-skywalks",
                 "loess-hills-snow", "farm-auction", "snake-alley-snow", "short-eared-owls", "amana-loom",
                 "quilting-bee", "dutch-letters", "decorah-eagle-nest", "cardinal-windbreak"],
    "wisconsin": ["mendota-iceboats", "pond-hockey", "cranberry-ice", "superior-ice-caves",
                 "supper-club-fish-fry", "ski-jump-night", "morning-milking", "flying-squirrels",
                 "custard-stand-snow", "snow-carvers", "kites-on-ice", "fresh-curds", "willow-river-swans",
                 "cana-island-ice"],
    "italy": ["alberobello-trulli", "bari-orecchiette", "vernazza-harbour", "matera-dusk", "cremona-violin",
                 "dolomites-meadow", "stromboli-sparks", "como-ferry", "appian-way-pines", "bologna-porticoes",
                 "naples-pizza-oven", "abruzzo-bear", "sardinia-cove", "vercelli-rice-fields"],
    "nevada": ["lonely-highway-diner", "basque-supper", "hoover-dam-arch", "fire-wave",
                 "great-basin-bristlecones", "sand-harbor-tahoe", "red-rock-bighorn", "desert-city-lights",
                 "elephant-rock", "ward-charcoal-ovens", "lamoille-canyon", "mount-charleston-snow",
                 "cathedral-gorge", "loneliest-road"],
    "spain": ["alhambra-evening", "mallorca-almonds", "ronda-bridge", "seville-oranges", "teide-snow",
                 "caceres-storks", "churros-chocolate", "cuenca-hanging-houses", "retiro-rowing",
                 "andujar-lynx", "la-geria-vines", "calcots-fire", "galicia-barnacles", "consuegra-mills"],
    "france": ["camargue-flamingos", "la-jument-storm", "chandeleur-crepes", "mimosa-hills",
                 "seine-bookstalls", "mont-blanc-ridge", "truffle-oaks", "pont-du-gard-frost",
                 "chenonceau-mist", "petanque-planes", "menton-lemons", "auvergne-volcanoes",
                 "carcassonne-snow", "paris-arcade"],
    "mexico": ["grey-whale-lagoon", "balloon-seller", "cortez-cactus-island", "blue-corn-tortillas",
                 "xochimilco-boats", "monarch-firs", "guanajuato-dusk", "bacalar-lagoon", "talavera-painter",
                 "blue-agave-rows", "copper-canyon-rail", "axolotl-canal", "mole-market", "quebrada-divers"],
    "mississippi": ["juke-joint", "float-shed", "ocean-springs-potter", "sunken-trace", "hot-tamales",
                 "bottle-tree", "engine-test", "horn-island", "shrimp-po-boy", "hollow-tree-bear",
                 "jackson-camellias", "square-bookshop", "longleaf-burn", "peeper-pond"],
    "netherlands": ["storm-barrier", "giethoorn-punt", "utrecht-wharf", "kings-day-boats", "tulip-heading",
                 "godwit-meadow", "wadden-walk", "drawbridge-bikes", "frisian-sails", "afsluitdijk-headwind",
                 "veluwe-piglets", "blanket-market", "flower-auction", "poffertjes-pan"],
    "ohio": ["toledo-glass", "salamander-night", "coaster-asleep", "erie-ice-shove", "pierogi-friday",
                 "ash-cave", "sap-sled", "heron-treetops", "glacial-grooves", "buckeye-candies",
                 "skunk-cabbage-thaw", "chili-spaghetti", "woodcock-dance", "dayton-hangar"],
    "nebraska": ["sorting-hill", "calf-in-the-cab", "platte-crane-roost", "chimney-rock-dusk",
                 "omaha-soda-fountain", "kolache-kitchen", "prairie-chicken-bus", "planted-forest",
                 "mammoth-parade", "old-market-rain", "sod-house-spring", "small-town-picture-house",
                 "sandhills-mailbox", "white-crane-stubble"],
    "thailand": ["three-wheels", "mango-sticky-rice", "salt-harvest", "songkran-street", "railay-climbers",
                 "folding-market", "raft-house-morning", "kui-buri-elephants", "golden-shower-road",
                 "papaya-salad", "boat-noodles", "boxing-gym-dawn", "star-kite-duel", "paper-umbrellas"],
    "north-carolina": ["barn-door-hoops", "flared-bow", "linn-cove-viaduct", "first-flight-lesson", "pollen-day",
                 "flytrap-two-touches", "groundhog-kiln", "ramp-skillet", "corolla-shade", "turtle-hospital",
                 "mitchell-last-snow", "dry-falls-behind", "sugar-cake-morning", "red-wolf-road"],
    "maryland": ["ten-layer-cake", "marble-steps", "wednesday-night-race", "house-on-legs",
                 "channel-marker-nest", "pedal-sculpture-race", "soft-shell-night", "snowball-stand",
                 "towpath-turtles", "skipjack-breeze", "first-crabs", "muddy-creek-falls", "glen-echo-carousel",
                 "lacrosse-barn"],
    "missouri": ["morel-secret", "dogwood-skipping-stones", "arch-sunrise", "fountains-on", "granite-elephants",
                 "whip-poor-will-count", "toasted-ravioli", "burnt-ends", "fanning-rocker", "fence-turns",
                 "katy-tunnel", "shut-ins-leap", "martin-house", "ha-ha-tonka-walls"],
    "morocco": ["hidden-sea-slab", "rose-harvest-dawn", "essaouira-blue-boats", "high-pour", "friday-couscous",
                 "ksar-dusk", "oasis-water-turn", "everyones-bread", "lantern-maker", "tangier-buzzards",
                 "zellige-star", "atlas-barley", "fez-tannery", "legzira-arch"],
    "indiana": ["round-barn", "runaway-wheel", "skyline-pinch", "owl-in-stone", "heavy-peonies",
                 "summer-santa", "tower-tree", "rocky-hollow", "trombone-maker", "duck-aqueduct",
                 "ball-of-paint", "mirror-cardinal", "sugar-cream-pie", "paper-plane-dome"],
    "delaware": ["passing-ship", "one-awning", "red-knots-tide", "runaway-umbrella", "flip-the-crab",
                 "cows-and-cones", "steam-car-tea", "horseshoe-moon", "inlet-bridge-night", "brandywine-tubes",
                 "wavy-pavement", "woodland-ferry", "plover-chicks", "everybody-looks"],
}

# The gallery's categories (`pixoo --profile <NAME> publish --category`). A design's comes from its meta.json.
CATEGORIES = {"default", "cartoon", "emoji", "everyday", "nature", "symbol", "pattern", "creative",
              "photo", "gadget", "business", "holiday"}

# The seasonal scenes were built in before the generators named their folders.
FOLDER = {"fourth-of-july": "independence-day"}

# The faces built in before this export: their titles and descriptions.
BUILT_IN = {
    "spring": ("Spring Blossoms", "A cherry tree in bloom at dusk, with a stone lantern and tulips. #spring #blossom #pixelart"),
    "summer": ("Summer Sunset", "The sun setting over the sea, with a palm and a beach umbrella. #summer #sunset #pixelart"),
    "autumn": ("Autumn Park", "Red and gold maples, a park bench and tumbling leaves. #autumn #fall #pixelart"),
    "winter": ("Winter Window", "Snow falling past a frosted window, with cocoa and a candle on the sill. #winter #snow #pixelart"),
    "new-year": ("New Year's Eve", "The ball drops over the city skyline at midnight. #newyear #fireworks #pixelart"),
    "valentines": ("Valentine's Table", "Roses, a love letter, glasses and candlelight. #valentines #love #pixelart"),
    "st-patricks": ("Lucky Rainbow", "A rainbow over the green, with shamrocks and a pot of gold. #stpatricksday #rainbow #pixelart"),
    "easter": ("Easter Basket", "A basket of painted eggs among the tulips. #easter #spring #pixelart"),
    "fourth-of-july": ("Fourth of July Porch", "Fireworks and fireflies over the trees, from a porch hung with bunting. #fourthofjuly #fireworks #pixelart"),
    "halloween": ("Jack-o'-Lanterns", "Three flickering jack-o'-lanterns, an owl in a bare tree and a full moon. #halloween #pumpkin #pixelart"),
    "thanksgiving": ("Thanksgiving Table", "A harvest table with turkey, pie, a cornucopia and candles. #thanksgiving #harvest #pixelart"),
    "fireplace": ("Holiday Hearth", "A cozy Christmas fireplace with string lights, stockings and a crackling fire. #christmas #cozy #pixelart"),
}


def category_of(template, d, known):
    """The gallery category the design is published under: its art's meta.json, else its face's,
    else what the catalogue already holds."""
    for meta in (d / "art" / "meta.json", d / "meta.json"):
        if meta.exists():
            category = json.loads(meta.read_text()).get("category")
            if category:
                break
    else:
        category = known.get(template, {}).get("category")
    if category not in CATEGORIES:
        raise SystemExit(f"{template}: gallery category {category!r} is not one of {sorted(CATEGORIES)}; "
                         "set `category` in its meta.json")
    return category


def collection_of(template):
    found = next((c for c, members in MEMBERS.items() if template in members), None)
    if found is None:
        raise SystemExit(f"{template} is in designs/catalogue.json but in no collection in MEMBERS")
    return found


def tags(description):
    return re.findall(r"#(\w+)", description)


def plain(description):
    return re.sub(r"\s*#\w+", "", description).strip()


def starting_at(scene, start):
    """The same loop, opening on frame `start`: the drawings of every layer that moves turn together
    and nothing else changes. A layer that moves on its own cannot start later, so it is refused."""
    if not start:
        return scene
    if not 0 < start < scene["frames"]:
        raise SystemExit(f"{scene['name']}: start {start} is not a frame of its {scene['frames']}")
    layers = []
    for layer in scene["layers"]:
        if layer["type"] != "sprite" or "to" in layer:
            raise SystemExit(f"{scene['name']}: `start` needs sprites, still or drawn frame by frame")
        if "poses" in layer:
            drawings = [layer["rows"], *layer["poses"]]
            if len(drawings) != scene["frames"]:
                raise SystemExit(f"{scene['name']}: `start` needs a drawing for every frame")
            drawings = drawings[start:] + drawings[:start]
            layer = dict(layer, rows=drawings[0], poses=drawings[1:])
        layers.append(layer)
    return dict(scene, layers=layers)


def built_in_scene(src, template):
    """A generated scene as it goes into src/render/scenes: named for its template, and opening on the
    `start` its meta.json asks for. regenerate.py --check compares with this too."""
    meta = src.with_name("meta.json")
    start = json.loads(meta.read_text()).get("start", 0) if meta.exists() else 0
    return dict(starting_at(json.loads(src.read_text()), start), name=template)


def write_scene(src, template):
    scene = built_in_scene(src, template)
    (SCENES / f"{template}.json").write_text(json.dumps(scene, separators=(",", ":")) + "\n")
    return scene


def gif(source, out, at):
    subprocess.run(["pixoo", "-q", "preview", source, "-o", str(out), "--scale", "4", "--at", at],
                   check=True, stdout=subprocess.DEVNULL)


README_HEAD = """# Designs

{count} animated designs for the Pixoo 64, built into `pixoo`. Each is a clock
face, where the panel draws the time and date. All but the Holiday Hearth also
come as an art version, with no clock and that space filled in. They are also
on the
[design library's site](https://briochepixels.com/).

```sh
pixoo show @tropical-beach        # the clock face
pixoo show @tropical-beach-art    # the art version
pixoo scene templates             # every name
```

The pictures below are the panel's 64x64 pixels at 4x, the faces drawn as at
{at}. A face puts the clock and date where the Holiday Hearth does, so one set
of Divoom clock-face settings fits them all (see
[docs/divoom-app.md](../docs/divoom-app.md)). `tools/` has the Python that
draws them and says how to change one or make your own.
"""

PER_ROW = 3


PLAYLISTS_HEAD = """<a id="playlists"></a>

## Playlists

Designs in an order that moves gently from one to the next in brightness
and colour, listed in [playlists.json](playlists.json).
"""


def playlists(catalogue):
    """The playlists section: each playlist's title, description and designs."""
    if not PLAYLISTS.exists():
        return []
    gifs, titles = {}, {}
    for d in catalogue["designs"]:
        gifs[d["template"]], titles[d["template"]] = d["face_gif"], d["title"]
        if "art" in d:
            gifs[d["art"]["template"]], titles[d["art"]["template"]] = d["art"]["gif"], d["art"]["title"]
    out = [PLAYLISTS_HEAD]
    for p in json.loads(PLAYLISTS.read_text(encoding="utf-8"))["playlists"]:
        missing = [n for n in p["designs"] if n not in gifs]
        if missing:
            raise SystemExit(f"designs/playlists.json: {p['id']} names designs not in the catalogue: {', '.join(missing)}")
        pics = " ".join(f'<img src="{gifs[n]}" width="48" alt="{titles[n]}" title="{titles[n]}">' for n in p["designs"])
        out.append(f'### {p["title"]}\n\n{p["description"]}\n\n{pics}\n')
    return out


def readme(catalogue, at):
    """The gallery page: per collection, a table of face and art GIFs, then the playlists."""
    designs = catalogue["designs"]
    out = [README_HEAD.format(count=len(designs), at=at)]
    toc = [f"- [{c['title']}](#{c['id']})" for c in catalogue["collections"]
           if any(d["collection"] == c["id"] for d in designs)]
    if PLAYLISTS.exists():
        toc.append("- [Playlists](#playlists)")
    out.append("\n".join(toc) + "\n")
    for c in catalogue["collections"]:
        members = [d for d in designs if d["collection"] == c["id"]]
        if not members:
            continue
        out.append(f'<a id="{c["id"]}"></a>\n\n## {c["title"]}\n\n{c["about"]}\n')
        rows = []
        for i in range(0, len(members), PER_ROW):
            cells = []
            for d in members[i:i + PER_ROW]:
                pics = f'<img src="{d["face_gif"]}" width="120" alt="{d["title"]}, clock face">'
                names = f'<code>@{d["template"]}</code>'
                if "art" in d:
                    a = d["art"]
                    pics += f' <img src="{a["gif"]}" width="120" alt="{a["title"]}, art version">'
                    names += f'<br><code>@{a["template"]}</code>'
                cells.append(f'<td align="center" valign="top">{pics}<br><b>{d["title"]}</b><br>{names}</td>')
            rows.append("<tr>" + "".join(cells) + "</tr>")
        out.append("<table>\n" + "\n".join(rows) + "\n</table>\n")
    out.extend(playlists(catalogue))
    return "\n".join(out)


def main():
    parser = argparse.ArgumentParser(
        description="\n\n".join(__doc__.strip().split("\n\n")[:1] + __doc__.strip().split("\n\n")[2:]),
        formatter_class=argparse.RawDescriptionHelpFormatter,
        usage="python3 designs/tools/export.py [--from DIR] [--at HH:MM] [slug ...]")
    parser.add_argument("--from", dest="src", default=DESIGNS, metavar="DIR",
                        help="the generators' output folder to read (default: %(default)s)")
    parser.add_argument("--at", default="10:08", metavar="HH:MM",
                        help="the time the face GIFs show (default: %(default)s)")
    parser.add_argument("only", nargs="*", metavar="slug", help="designs to export (default: all)")
    args = parser.parse_args()
    every = [t for members in MEMBERS.values() for t in members]
    bad = [n for n in args.only if n not in every]
    if bad:
        parser.error(f"unknown design {', '.join(bad)}; the designs are {', '.join(every)}")
    src, at, only = Path(args.src).expanduser(), args.at, args.only
    catalogue = json.loads(CATALOGUE.read_text()) if CATALOGUE.exists() else {"designs": []}
    known = {d["template"]: d for d in catalogue["designs"]}
    GALLERY.mkdir(parents=True, exist_ok=True)

    for members in MEMBERS.values():
        for template in members:
            if only and template not in only:
                continue
            d = src / FOLDER.get(template, template)
            built_in = template in BUILT_IN
            face_done = built_in or (d / "FINAL").exists()
            art_done = (d / "art" / "FINAL").exists() or (not built_in and (d / "FINAL").exists())
            if not face_done:
                continue
            if built_in:
                title, description = BUILT_IN[template]
                face = json.loads((SCENES / f"{template}.json").read_text()) if template != "fireplace" else None
            else:
                meta = json.loads((d / "meta.json").read_text())
                title, description = meta["title"], meta["description"]
                face = write_scene(d / "scene.json", template)
            source = f"@{template}" if built_in else str(SCENES / f"{template}.json")
            gif(source, GALLERY / f"{template}.gif", at)
            entry = {
                "template": template,
                "title": title,
                "description": plain(description),
                "tags": tags(description),
                "collection": collection_of(template),
                "category": category_of(template, d, known),
                "face_gif": f"gallery/{template}.gif",
            }
            if face is not None:
                entry.update(frames=face.get("frames", 1), speed_ms=face.get("speed_ms", 100))
                text = {t["kind"]: t["color"] for t in face.get("device_text", [])}
                entry.update(clock=text.get("clock"), date=text.get("month_day"))
            if art_done and (d / "art" / "scene.json").exists():
                art_meta = json.loads((d / "art" / "meta.json").read_text())
                write_scene(d / "art" / "scene.json", f"{template}-art")
                gif(str(SCENES / f"{template}-art.json"), GALLERY / f"{template}-art.gif", at)
                entry["art"] = {
                    "template": f"{template}-art",
                    "title": art_meta["title"],
                    "description": plain(art_meta["description"]),
                    "gif": f"gallery/{template}-art.gif",
                }
            elif "art" in known.get(template, {}):
                entry["art"] = known[template]["art"]
            known[template] = entry
            print(f"exported {template}{' and its art' if 'art' in entry else ''}")

    order = [t for members in MEMBERS.values() for t in members]
    # A design moved to another collection in MEMBERS moves without a new export.
    for entry in known.values():
        entry["collection"] = collection_of(entry["template"])
    catalogue = {
        "schema": "pixoo-designs/v1",
        "collections": [{"id": c, "title": t, "about": a} for c, t, a in COLLECTIONS],
        "designs": sorted(known.values(), key=lambda e: order.index(e["template"])),
    }
    CATALOGUE.write_text(json.dumps(catalogue, indent=1, ensure_ascii=False) + "\n")
    (ROOT / "designs/README.md").write_text(readme(catalogue, at))
    print(f"{len(catalogue['designs'])} designs in {CATALOGUE.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
