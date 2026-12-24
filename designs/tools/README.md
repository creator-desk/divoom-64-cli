# Design generators

The Python that draws the built-in designs. Each design has a script that
writes its clock face and art version as `pixoo-scene/v1` JSON. `export.py`
copies finished designs into `src/render/scenes/`, where `pixoo show @<name>`
finds them, and renders the GIFs in `designs/gallery/`.

## Requirements

- Python 3 with numpy and Pillow:

  ```sh
  make designs-venv     # .venv, from designs/tools/requirements.txt
  ```

- `pixoo` on PATH, built from this checkout (`make build`, then
  `export PATH=$PWD/target/debug:$PATH`, or `make install`). The generators
  check and preview with it. A few also take colours from what it renders:
  the lamplight in lake-cabin and redwood-forest, and the sky behind every
  seasonal art version's additions. A different build can draw those
  differently.

Commands below are run from the repository root with that Python: activate
it first (`source .venv/bin/activate`), so `python3` in the examples is
`.venv/bin/python`.

## What is here

| Path | What it is |
|------|------------|
| `regenerate.py` | Runs the generators, all or some, and compares the result with the built-in scenes |
| `export.py` | Copies finished designs into `src/render/scenes/`, `designs/gallery/` and `designs/catalogue.json` |
| `paths.py` | Where output and scratch files go |
| `landscape/` | The landscape designs: one script per design (`alpine_lake.py` draws `@alpine-lake`), `landkit.py` and `lib.py` underneath them all, a kit for each collection (`coasts_kit.py`, `mountains_kit.py`, `countryside_kit.py`, `forests_kit.py`, `water_kit.py`, `places_kit.py`, `night_kit.py`), and `hearth_kit.py`, the room `hearth.py` and `hearth_christmas.py` share |
| `landscape/review.py`, `landscape/sheet.py` | Review sheets of built designs; `sheet.py --frame mid\|first\|N` picks the frame shown, each design's middle frame by default |
| `paint_kit.py` | Painting in materials, for any series: material ramps lit by lights and tints, and the split into still, light and moving layers. Winter Nights uses it; `coffee_kit.py` still has its own copy |
| `winter_nights/` | The Winter Nights series: `winter_kit.py`, what its designs share (sky, snow, pines, lamplight, the clock and date layout); `outdoors.py`, the outdoor scenes' shared pieces; `town_kit.py`, the snowy old town's houses, chimneys, lit windows, lamps and lights (Christmas Eve, Old Québec, Countdown); `indoors.py`, the windowsill designs' window, night view, sill and candle flames (Snow Globe, Kwanzaa, Cocoa by the Window); one script per design (`winter_solstice.py` draws `@winter-solstice`) and `tunes/`, each design's tune. The `winter-nights` collection. `sled_dogs.py`, a sled-dog team at dawn, draws with the same kit and belongs to the `days-to-mark` collection |
| `coffee/` | The coffee designs, one café at sunrise: `espresso_pull.py`, `latte_art.py`, `matcha_latte.py`, `ube_latte.py`, and `coffee_kit.py` underneath them (materials lit by the sunbeam and a candle, the window, tiles, counter, glassware, steam, motes). The latte-art close-ups, one cup from straight above with the pattern poured in it: `latte_heart.py`, `latte_rosetta.py`, `latte_tulip.py`, `latte_swan.py`, `latte_teddy.py`, and `latte_kit.py` underneath them (the cup and saucer, the pattern as a milk field, the pull-through, the pitcher and etching pick, and the settle that sinks the art back into the crema to close the loop). Coffee brewed round the world: `moka_pot.py`, `pour_over.py`, `phin_drip.py` (Vietnamese iced coffee) and `turkish_coffee.py`, each its own room, painted in materials with `paint_kit.py`. A café counter in the morning, `cafe_counter.py`, and an affogato by a window, `affogato.py`, and a jar of cold brew on a sunny sill, `cold_brew.py`, a glass of whipped coffee, `whipped_coffee.py`, and a mug of chai by a rainy window, `chai_latte.py`. `pi_day.py`, Pi Day, draws with the same kit and belongs to the `days-to-mark` collection. `tunes/` holds each design's tune. The `coffee-bar` collection |
| `film/` | Film I: After Dark, film genres at night: `film_kit.py`, what they share (light worked out in 3D so it falls through blinds and windows onto a room's surfaces, neon signs, rain on glass and in the air, splashes, reflections, smoke), and one script per design (`noir_office.py`, `noir_alley.py`, `heist_vault.py`, `night_train_mystery.py`, `spy_rooftop.py`, `house_on_the_hill.py`, `drive_in.py`, `gothic_castle.py`, `mad_lab.py`, `speakeasy.py`, `stakeout.py`). `tunes/` holds each design's tune. The `film-after-dark` collection |
| `games/` | Games I: Arcade Night, an arcade and a game of our own for each arcade genre, Games II: Quests, games of quests and quiet work, and Games III: Summer Games, outdoor and arcade games in summer light: `games_kit.py`, what they share (screen light spilling on a room, sprites in fixed colours, starfields, a score line, small capitals), and one script per design (`arcade_after_hours.py`, `platformer_fox.py`, `star_shooter.py`, `brick_breaker.py`, `pinball_table.py`, `hedge_maze_chase.py`, `street_brawler.py`, `top_down_racer.py`, `dance_pad.py`, `claw_machine.py`, `high_score.py`; `starting_village.py`, `dungeon_corridor.py`, `boss_battle.py`, `farm_life.py`, `fishing_pier.py`, `adventure_room.py`, `tower_defense.py`, `cave_explorer.py`, `quest_board.py`, `city_builder.py`, `survival_camp.py`; `kart_race.py`, `beach_volleyball.py`, `surf_game.py`, `skate_park.py`, `mini_golf.py`, `penalty_kick.py`, `endless_runner.py`, `gem_match.py`, `stealth_mission.py`, `biplane_loop.py`, `speedboat_slalom.py`). `tunes/` holds each design's tune. The `games-arcade-night`, `games-quests` and `games-summer` collections |
| `brioche/` | `hello_brioche.py`, the Brioche Pixels loaf's hello, with its tune in `tunes/`. `loaf_views.json` is the loaf, drawn from six sides at two sizes. The `brioche` collection |
| `lanterns/` | Lanterns and Hearts, the February holidays by lantern light: `lanterns_kit.py`, what they share (paper lanterns that sway on their cords, lantern, candle and window light, dusk and night skies, signboards and couplets that carry marks rather than characters, the clock and date colours), and one script per design (`lantern_street.py`, `groundhog_day.py`, `lion_dance.py`, `red_envelopes.py`, `firecracker_gate.py`, `year_of_the_goat.py`, `ramadan_lanterns.py`, `mardi_gras_parade.py`, `love_letters.py`, `penguin_pebble.py`, `valentine_window.py`). `tunes/` holds each design's tune. The `lanterns-and-hearts` collection. `eid_moon.py`, Eid al-Fitr on a lantern-lit rooftop, and `seder_table.py`, Passover by candlelight, draw with the same kit and belong to the `days-to-mark` collection |
| `cities/` | Cities after Dark, cities at dusk and night: `cities_kit.py`, what they share (the blue-hour and night skies behind the clock, a moon, lit windows, street lamps and their halos, cool shop light, wet streets that catch the light, a per-pixel blink check), and one script per design (`tokyo_side_street.py`, `harbour_lights.py`, `water_towers.py`, `canal_houses.py`, `lisbon_tram.py`, `lantern_river.py`, `night_market.py`, `havana_seawall.py`, `bosphorus_ferry.py`, `bay_cable_car.py`, `paris_rooftops.py`, `elevated_train.py`). `tunes/` holds each design's tune. The `cities-after-dark` collection |
| `music/` | Music I: Late Night Radio, a music genre late at night in each design: `music_kit.py`, what they share (neon tubes that hum slowly, lamp and spotlight light, wood, brass, vinyl and chrome, night and dusk skies, a seamless scroll, a per-pixel blink check), and one script per design (`synthwave_drive.py`, `jazz_trio.py`, `blues_porch.py`, `rainy_day_beats.py`, `disco_floor.py`, `vaporwave_mall.py`, `karaoke_booth.py`, `record_shop.py`, `on_air.py`, `piano_bar.py`, `rooftop_sax.py`). `tunes/` holds each design's tune. The `music-late-night-radio` collection |
| `woodblock/` | Artists I: The Floating World, Japanese woodblock prints by Hokusai, Hiroshige and Yoshida redrawn at 64 pixels: `woodblock_kit.py`, what they share (flat printed colour, keylines, bokashi bands of graded colour, Prussian blue and indigo, the clock and date colours, a per-pixel blink check), and one script per design (`great_wave.py`, `red_fuji.py`, `plum_garden.py`, `sudden_shower.py`, `evening_snow.py`, `ryogoku_fireworks.py`, `moon_pine.py`, `kirifuri_falls.py`, `ejiri_gust.py`, `sailing_boats.py`). `tunes/` holds each design's tune. The `artists-floating-world` collection |
| `frontier/` | Film II: Frontier and Adventure, adventure film genres: `frontier_kit.py`, what they share (desert, sea, jungle and stone ramps, sunset, dusty day and moonlit skies, shadows cast on the ground, dust, haze, mist and smoke that rise and fade once per pixel, poses held still, the blink, flash and flicker checks), and one script per design (`high_noon_street.py`, `cattle_drive.py`, `broadside.py`, `jungle_ruins.py`, `samurai_duel.py`, `mountain_temple.py`, `caravan.py`, `open_road.py`, `castle_siege.py`, `longship.py`, `treasure_map.py`). `tunes/` holds each design's tune. The `film-frontier` collection |
| `days/` | Days to Mark designs that need no series kit: `glitch.py`, April Fools' Day, `earth_day.py`, `carp_streamers.py`, Children's Day in Japan, `flowers_for_mom.py`, Mother's Day, `sea_turtle.py`, World Turtle Day, `poppy_field.py`, Memorial Day, `pride_parade.py`, `juneteenth.py`, `fathers_day.py`, `bon_dance.py`, Obon, `last_swim.py`, the end of summer, `grandparents_kitchen.py`, Grandparents Day, and `mid_autumn_moon.py`, the Mid-Autumn Festival. `tunes/` holds each design's tune. The `days-to-mark` collection |
| `wild/` | Wild Places, the world's most striking natural places, one a week: `wild_kit.py`, what they share (granite, snow, ice, glacial water, sandstone, sand, clay, jungle, forest, scrub, mist and alpenglow ramps; sunrise, pale day and dusk skies; the ink clock and aubergine date checked at 4.5:1 on each; atmospheric haze by distance; light that swells once a loop; mist and steam that rise and fade once per pixel; falling-water streaks along their own lines; water reflections with a slow ripple; a bird gliding at sub-pixel places; drifting particles with their spacing rule; the blink, flash, single-flicker and text-contrast checks; the review views), and one script per design (`patagonia_towers.py`, `floating_pillars.py`, `superbloom.py`, `slot_canyon.py`, `lofoten_village.py`, `limestone_bay.py`, `baobab_avenue.py`, `dead_valley.py`, `geyser_basin.py`, `giant_tortoise.py`, `salt_flat_mirror.py`, `victoria_falls.py`, `stone_forest.py`, `cenote_light.py`). `tunes/` holds each design's tune. The `wild-places` collection |
| `spring/` | Spring Arrives, March in fresh spring light: `spring_kit.py`, what they share (spring greens, blossom pinks, daffodil yellow, sky blues, wood and stone ramps; soft morning, midday and pastel dusk skies; the navy-ink clock and plum date checked on each; slow whole-pixel glides and bobs; water glints; sub-pixel drifting particles for petals, powder and rain with their spacing rule; a per-pixel blink check and the single-flicker check), and one script per design (`sugar_shack.py`, `cherry_blossom_river.py`, `kite_day.py`, `pub_session.py`, `spring_lambs.py`, `robin_nest.py`, `nowruz_table.py`, `spring_equinox.py`, `holi_colours.py`, `spring_shower.py`, `first_planting.py`, `egg_hunt.py`). `tunes/` holds each design's tune. The `spring-arrives` collection |
| `stage/` | Music II: Stage and Street, a music genre played outdoors or on a small stage in each design: `stage_kit.py`, what they share (golden-hour, dusk and night skies, wood, brass, chrome, denim, brick, cloth, skin and hair ramps, lamps and string lights and the light they throw, one palette for both versions, and the text, blink, flicker and flash checks), and one script per design (`garage_band.py`, `honky_tonk.py`, `beach_sound_system.py`, `surf_rock.py`, `block_party.py`, `marching_band.py`, `bluegrass_porch.py`, `mariachi_plaza.py`, `steel_pan.py`, `subway_busker.py`, `basement_show.py`). `tunes/` holds each design's tune. The `music-stage-street` collection. Music III: Summer Festival, music at summer festivals and street parties, draws with the same kit (`festival_main_stage.py`, `symphony_under_stars.py`, `salsa_street.py`, `taiko_drums.py`, `flamenco_courtyard.py`, `seaside_bandstand.py`, `rooftop_dj.py`, `folk_festival.py`, `gamelan.py`): the `music-summer-festival` collection |
| `painters/` | Artists II: Colour and Light, modern paintings reinterpreted at 64 pixels: `painters_kit.py`, what they share (paint ramps, the light and dark clock pairs, brush lanes that follow a direction field, strokes, dashes that travel slowly along a lane, touches, dot patterns, small round discs, one palette for both versions, and the text, blink, flicker, jump and loop-seam checks), and one script per design (`starry_night.py`, `castle_and_sun.py`, `sunflowers.py`, `water_lily_bridge.py`, `impression_sunrise.py`, `grande_jatte.py`, `the_kiss.py`, `the_scream.py`, `mondrian_red_plane.py`, `several_circles.py`, `cafe_terrace.py`). `tunes/` holds each design's tune. The `artists-colour-light` collection. Artists III: Summer Light, paintings of summer light, draws with the same kit (`woman_with_parasol.py`, `sorolla_seashore.py`, `boating_party.py`, `breezing_up.py`, `wheatfield_cypresses.py`, `open_window_collioure.py`, `klimt_farm_garden.py`, `monet_water_lilies.py`, `monet_poppies.py`): the `artists-summer-light` collection |
| `outthere/` | Film III: Out There, science-fiction film scenes of our own: `outthere_kit.py`, what they share (space, metal and light ramps, the light and dark clock pairs, turning planets with a day and a night side, still stars, soft beams and glows, smoke puffs, shapes at any angle, one palette for both versions, and the same checks as `painters/`), and one script per design (`space_station.py`, `voyage_to_the_moon.py`, `rocket_launch.py`, `saucers_main_street.py`, `harbour_monster.py`, `robot_in_the_rain.py`, `neon_megacity.py`, `time_machine.py`, `three_moons.py`, `deep_sea_base.py`, `asteroid_miners.py`). `tunes/` holds each design's tune. The `film-out-there` collection. `moon_landing.py`, the first Moon landing, draws with the same kit and belongs to the `days-to-mark` collection |
| `postcards/` | Summer Postcards, a summer town or shore in each design: `postcards_kit.py`, what they share (sunny, golden, candy and fog skies, the clock and date checked on each, slow light that swells once a loop, small sprites at sub-pixel places, glints, a sun path, reflections, fog, a lighthouse beam, and the text, blink, flicker and flash checks), and one script per design (`boardwalk.py`, `lighthouse_fog.py`, `five_villages.py`, `narrowboats.py`, `overwater_huts.py`, `steep_street.py`, `blue_town.py`, `colourful_harbour.py`, `walled_city.py`, `cliff_waterfall.py`, `island_windmills.py`, `midnight_sun.py`). `tunes/` holds each design's tune. The `summer-postcards` collection. The `winter-postcards` collection draws with the same kit, each design with its own winter ramps (`alpine_viaduct.py`, `frozen_falls.py`, `kyoto_snow.py`, `prague_snow.py`, `edinburgh_snow.py`, `park_in_snow.py`, `lapland_reindeer.py`, `pines_at_dawn.py`, `dancing_cranes.py`, `ice_lantern_city.py`, `granite_valley_winter.py`). The `islands` collection draws with it too (`blue_grotto.py`, `mont_saint_michel.py`, `burano.py`), and `eclipse_luxor.py`, the total eclipse over Luxor, belongs to the `days-to-mark` collection. The `hawaii` collection, Hawaii in winter, draws with it as well (`humpback_maui.py`, `haleakala_sunrise.py`, `road_to_hana.py`, `napali_coast.py`, `waimea_canyon.py`, `hanalei_taro.py`, `north_shore_surf.py`, `diamond_head_sunset.py`, `hanauma_bay.py`, `rainbow_falls.py`, `punaluu_turtles.py`, `manta_night.py`, `kilauea_lava.py`, `lava_ocean_entry.py`). The `quebec` collection, Québec in deep winter, draws with it too (`dufferin_slide.py`, `petit_champlain.py`, `carnaval_ice_palace.py`, `ice_canoe_race.py`, `levis_ferry.py`, `montmorency_falls.py`, `ile_dorleans.py`, `ice_hotel.py`, `saguenay_ice_fishing.py`, `laurentian_cabin.py`, `charlevoix_train.py`, `beaver_lake_skate.py`, `old_montreal_snow.py`, `harp_seal_ice.py`). The `louisiana` collection, Louisiana in carnival season, draws with it as well (`french_quarter_rain.py`, `king_cake.py`, `jackson_square.py`, `beignets.py`, `st_charles_streetcar.py`, `shotgun_houses.py`, `riverboat_dusk.py`, `crawfish_boil.py`, `cajun_dance_hall.py`, `atchafalaya_houseboat.py`, `evangeline_oak.py`, `spoonbills.py`, `grand_isle_pelicans.py`, `causeway_fog.py`). The `yukon` collection, the Yukon in late winter, draws with it too (`aurora_tent.py`, `dawson_ice_fog.py`, `klondike_sternwheeler.py`, `miles_canyon.py`, `kluane_dall_sheep.py`, `yukon_river_ice.py`, `emerald_lake_ice.py`, `kaskawulsh_ski_plane.py`, `carcross_dunes.py`, `hot_springs_frost.py`, `dempster_highway.py`, `tagish_ice_fishing.py`, `wood_bison.py`). The `colorado` collection, Colorado in late winter, draws with it as well (`hanging_lake.py`, `snowplow_pass.py`, `ouray_ice.py`, `telluride_gondola.py`, `aspen_snow.py`, `pronghorn_plains.py`, `maroon_bells_snow.py`, `garden_of_the_gods.py`, `great_sand_dunes.py`, `animas_steam_train.py`, `mesa_verde_snow.py`, `sandhill_cranes.py`, `black_canyon.py`, `denver_dusk.py`). The `florida` collection, Florida at the end of winter, draws with it too (`cape_launch.py`, `emerald_coast_dunes.py`, `st_augustine_fort.py`, `art_deco_night.py`, `key_west_sunset.py`, `everglades_airboat.py`, `little_havana.py`, `orange_blossom.py`, `sanibel_shells.py`, `dry_tortugas.py`, `seven_mile_bridge.py`, `manatee_spring.py`, `ichetucknee_springs.py`, `mangrove_tunnel.py`). The `arizona` collection, Arizona in early spring, draws with it as well (`flagstaff_dark_sky.py`, `route_66_neon.py`, `grand_canyon_snow.py`, `superbloom_saguaro.py`, `salt_river_horses.py`, `cathedral_rock.py`, `organ_pipe.py`, `javelinas.py`, `horseshoe_bend.py`, `chiricahua_hoodoos.py`, `vermilion_cliffs.py`, `petrified_forest.py`, `jerome_hillside.py`, `lake_powell.py`). The `utah` collection, Utah as winter turns to spring, draws with it too (`zion_narrows.py`, `goblin_valley.py`, `fisher_towers.py`, `delicate_arch_snow.py`, `coral_pink_dunes.py`, `wasatch_powder.py`, `bonneville_avocets.py`, `antelope_island_bison.py`, `capitol_reef_blossom.py`, `mesa_arch_sunrise.py`, `bryce_hoodoos_snow.py`, `flaming_gorge.py`, `natural_bridges_stars.py`, `dead_horse_point.py`). The `georgia` collection, Georgia in early spring, draws with it as well (`okefenokee_canoe.py`, `tallulah_gorge.py`, `peach_blossom_orchard.py`, `macon_cherry_blossoms.py`, `golden_isles_marsh.py`, `atlanta_dogwoods.py`, `amicalola_falls.py`, `chattooga_raft.py`, `vidalia_fields.py`, `providence_canyon.py`, `cumberland_horses.py`, `jekyll_driftwood.py`, `tybee_lighthouse.py`, `savannah_azaleas.py`). The `texas` collection, Texas in spring, draws with it as well (`guadalupe_peak.py`, `balmorhea_pool.py`, `galveston_shrimp_boats.py`, `austin_bats.py`, `stock_tank_windmill.py`, `wind_farm_sunset.py`, `palo_duro_canyon.py`, `terlingua_ghost_town.py`, `bluebonnets_hill_country.py`, `marfa_lights.py`, `chisos_window.py`, `brisket_smoker.py`, `san_antonio_river_walk.py`, `santa_elena_canyon.py`). The `washington` collection, Washington in spring, draws with it as well (`seattle_ferry.py`, `seattle_houseboats.py`, `chelan_orchards.py`, `lime_kiln_lighthouse.py`, `mount_st_helens.py`, `dry_falls.py`, `ruby_beach.py`, `fish_market_stall.py`, `palouse_hills.py`, `skagit_tulips.py`, `mount_rainier_dawn.py`, `diablo_lake.py`, `deception_pass.py`, `hoh_rainforest.py`). The `virginia` collection, Virginia in April, draws with it as well (`great_dismal_swamp.py`, `virginia_bluebells.py`, `norfolk_tugs.py`, `skyline_drive.py`, `tangier_island.py`, `great_falls_potomac.py`, `virginia_vineyard.py`, `mabry_mill.py`, `alexandria_dusk.py`, `richmond_rapids.py`, `chesapeake_oyster_boat.py`, `chincoteague_ponies.py`, `old_rag_summit.py`, `cape_henry_lighthouse.py`). The `tennessee` collection, Tennessee in April, draws with it as well (`memphis_bridge.py`, `fall_creek_falls.py`, `quilt_porch.py`, `hot_chicken.py`, `chattanooga_incline.py`, `walking_horses.py`, `roan_mountain_balds.py`, `reelfoot_lake.py`, `smokies_wildflowers.py`, `cades_cove.py`, `roaring_fork.py`, `underground_lake.py`, `nashville_neon.py`, `recording_studio.py`). The `kentucky` collection, Kentucky at the turn of May, draws with it as well (`bourbon_barrels.py`, `burgoo_kettle.py`, `cumberland_falls_moonbow.py`, `louisville_footbridge.py`, `mammoth_cave.py`, `stone_fence_lane.py`, `lake_cumberland.py`, `hat_shop_window.py`, `black_barn.py`, `cumberland_gap.py`, `mint_julep.py`, `race_day.py`, `red_river_gorge.py`, `bluegrass_foals.py`). The `british-columbia` collection, British Columbia in May, draws with it as well (`stanley_park_seawall.py`, `grizzly_estuary.py`, `okanagan_vineyard.py`, `tofino_surf.py`, `sandpiper_flock.py`, `camas_meadow.py`, `haida_gwaii_beach.py`, `gulf_islands_ferry.py`, `lynn_canyon_bridge.py`, `howe_sound.py`, `helmcken_falls.py`, `cathedral_grove.py`, `vancouver_dusk.py`, `victoria_harbour.py`). The `california` collection, California in May, draws with it as well (`taco_truck.py`, `joshua_tree_stars.py`, `emerald_bay_tahoe.py`, `channel_islands_fox.py`, `yosemite_falls_spring.py`, `venice_canals_california.py`, `la_jolla_cove.py`, `san_francisco_rowhouses.py`, `golden_gate_fog.py`, `mono_lake_tufa.py`, `monterey_harbour.py`, `jacaranda_street.py`, `mount_whitney_dawn.py`, `sequoia_giants.py`). The `oregon` collection, Oregon in late May, draws with it as well (`painted_hills.py`, `smith_rock_climbers.py`, `oregon_dunes_dusk.py`, `steens_wild_horses.py`, `bridge_lift.py`, `mount_hood_orchards.py`, `wallowa_lake.py`, `crater_lake_snow.py`, `gorge_wildflowers.py`, `rogue_river_drift.py`, `multnomah_falls.py`, `portland_roses.py`, `food_cart_pod.py`, `yaquina_head_light.py`). The `oklahoma` collection, Oklahoma in late May, draws with it as well (`black_mesa_stars.py`, `tulsa_deco.py`, `rodeo_dusk.py`, `okc_canal_dusk.py`, `natural_falls_hollow.py`, `red_dirt_road.py`, `tallgrass_bison.py`, `onion_burger_diner.py`, `gloss_mountains.py`, `wichita_mountains_longhorns.py`, `salt_plains_shorebirds.py`, `supercell_horizon.py`, `wheat_elevator.py`, `turner_falls.py`). The `new-york` collection, New York in early June, draws with it as well (`erie_canal_lock.py`, `letchworth_gorge.py`, `finger_lakes_sail.py`, `hudson_lighthouse.py`, `adirondack_loons.py`, `brooklyn_bridge_dawn.py`, `montauk_light.py`, `niagara_falls_boat.py`, `harbour_ferry_liberty.py`, `fire_escape_garden.py`, `watkins_glen.py`, `brownstone_stoop.py`, `pizza_slice_window.py`, `corner_store_cat.py`). The `newfoundland-labrador` collection, Newfoundland and Labrador in June, draws with it as well (`capelin_roll.py`, `kitchen_party.py`, `fishing_stage.py`, `gros_morne_fjord.py`, `elliston_puffins.py`, `tablelands.py`, `battle_harbour.py`, `jellybean_row.py`, `trinity_harbour.py`, `cape_spear_sunrise.py`, `iceberg_alley.py`, `fogo_island_rocks.py`, `cape_st_marys_gannets.py`, `torngat_mountains.py`). The `nova-scotia` collection, Nova Scotia in June, draws with it as well (`lunenburg_waterfront.py`, `lupin_road.py`, `peggys_cove.py`, `fundy_low_tide.py`, `cabot_trail.py`, `burntcoat_flowerpots.py`, `annapolis_orchards.py`, `fiddle_ceilidh.py`, `sable_island_horses.py`, `tidal_bore_rafts.py`, `lobster_supper.py`, `digby_scallop_boats.py`, `halifax_ferry.py`, `kejimkujik_canoe.py`). The `south-dakota` collection, South Dakota in June, draws with it as well (`badlands_milky_way.py`, `jewel_cave.py`, `falls_of_the_big_sioux.py`, `chislic_fair.py`, `needles_tunnel.py`, `sylvan_lake.py`, `missouri_river_bluffs.py`, `spearfish_canyon.py`, `glacial_lakes_grebes.py`, `badlands_sunrise.py`, `prairie_barn_owls.py`, `prairie_dog_town.py`, `steam_train_hills.py`, `custer_bison_road.py`). The `wyoming` collection, Wyoming at midsummer, draws with it as well (`moose_willow_pond.py`, `wild_mustangs_red_desert.py`, `fossil_butte.py`, `lower_falls_yellowstone.py`, `grand_prismatic.py`, `bighorn_waterfall_switchbacks.py`, `lamar_valley_dawn.py`, `snowy_range_flowers.py`, `thermopolis_terraces.py`, `teton_meadow.py`, `wind_river_alpine_lake.py`, `devils_tower_dusk.py`, `snake_river_bend.py`, `chuckwagon_supper.py`). The `manitoba` collection, Manitoba in July, draws with it as well (`prairie_thunderstorm.py`, `winnipeg_forks_dusk.py`, `riding_mountain_bison.py`, `lake_winnipeg_beach.py`, `clover_honey.py`, `hudson_bay_shore.py`, `whiteshell_canoe.py`, `churchill_belugas.py`, `delta_marsh_grebes.py`, `perogy_supper.py`, `old_pinawa_dam.py`, `canola_horizon.py`, `hecla_lighthouse.py`, `pisew_falls.py`). The `maine` collection, Maine in July, draws with it as well (`maine_loon_night.py`, `lobster_shack_dusk.py`, `tidal_cove_kayaks.py`, `portland_head_surf.py`, `lobster_boat_dawn.py`, `moosehead_moose_canoe.py`, `windjammer_penobscot.py`, `katahdin_evening.py`, `monhegan_cliffs.py`, `stonington_harbour.py`, `blueberry_barrens.py`, `lake_dock_jump.py`, `acadia_cadillac_sunrise.py`, `jordan_pond_carriage_road.py`). The `prince-edward-island` collection, Prince Edward Island in July, draws with it as well (`strawberry_social.py`, `charlottetown_rowhouses.py`, `glowing_bay.py`, `red_clay_road.py`, `potato_blossom_field.py`, `greenwich_boardwalk.py`, `red_cliffs_cavendish.py`, `hay_bales_shore.py`, `mussel_kitchen.py`, `oyster_tongers_bay.py`, `victoria_by_the_sea.py`, `north_cape_turbines.py`, `confederation_trail.py`, `singing_sands.py`). The `michigan` collection, Michigan in July, draws with it as well (`sleeping_dunes_overlook.py`, `cherry_harvest.py`, `mackinac_carriage_street.py`, `grand_haven_pier.py`, `pictured_rocks_kayaks.py`, `cruise_night.py`, `detroit_riverfront_night.py`, `torch_lake_sandbar.py`, `petoskey_stone_hunt.py`, `keweenaw_copper_light.py`, `isle_royale_moose.py`, `tahquamenon_falls.py`, `straits_bridge_dusk.py`, `crane_marsh_sunrise.py`). The `montana` collection, Montana in August, draws with it as well (`lookout_tower_stars.py`, `butte_headframes.py`, `going_to_the_sun.py`, `makoshika_hoodoos.py`, `lake_mcdonald_stones.py`, `flathead_cherry_stand.py`, `logan_pass_goats.py`, `county_dance_grange.py`, `grinnell_glacier_lake.py`, `missouri_breaks_canoe.py`, `big_sky_hay.py`, `bison_range_mission.py`, `virginia_city_boardwalk.py`, `blackfoot_fly_fishing.py`). The `alberta` collection, Alberta in August, draws with it as well (`icefields_parkway.py`, `moraine_lake_canoes.py`, `jasper_elk_river.py`, `perseid_campfire_prairie.py`, `sunflower_prairie_storm.py`, `grain_elevator_row.py`, `dinosaur_dig.py`, `edmonton_river_valley.py`, `banff_hot_pool.py`, `calgary_footbridge.py`, `waterton_prairie_wind.py`, `athabasca_glacier_toe.py`, `drumheller_hoodoos.py`, `maligne_lake.py`). The `nunavut` collection, Nunavut in August, draws with it as well (`iqaluit_hillside.py`, `polar_bear_shore_walk.py`, `tundra_turning_red.py`, `cotton_grass_tundra.py`, `floe_edge_walrus.py`, `narwhal_sound.py`, `cambridge_bay_first_aurora.py`, `bylot_seabird_cliffs.py`, `arctic_char_drying.py`, `arctic_football.py`, `sealift_day.py`, `ice_cap_flight.py`, `auyuittuq_asgard.py`, `soper_river_falls.py`). The `minnesota` collection, Minnesota in late August, draws with it as well (`split_rock_light.py`, `voyageurs_houseboat_aurora.py`, `fair_food_on_a_stick.py`, `boundary_waters_portage.py`, `wild_rice_lake.py`, `duluth_lift_bridge.py`, `monarch_prairie.py`, `loon_family_lake.py`, `gooseberry_cascade.py`, `bluff_country_river.py`, `butter_corn_stand.py`, `headwaters_stones.py`, `minneapolis_stone_arch.py`, `lake_cabin_screen_porch.py`). The `northwest-territories` collection, the Northwest Territories in late summer, draws with it as well (`tuktoyaktuk_pingos.py`, `smoking_hills.py`, `bush_cabin_woodsmoke.py`, `caribou_autumn_crossing.py`, `virginia_falls_nahanni.py`, `inuvik_long_dusk.py`, `yellowknife_houseboats_aurora.py`, `aurora_watch_fire.py`, `cirque_climbers_tent.py`, `mackenzie_delta_flight.py`, `nahanni_first_canyon.py`, `great_slave_sail.py`, `great_bear_trout.py`, `alexandra_falls.py`). The `film-summer-matinee` collection, summer film genres, draws with it as well (`beach_party_movie.py`, `storm_chasers.py`, `bottom_of_the_ninth.py`, `dojo_showdown.py`, `the_lost_world.py`, `rooftop_hero.py`, `big_number.py`, `coast_chase.py`, `rooftop_cinema.py`, `sunken_treasure.py`). The `underwater` collection, underwater scenes, draws with it as well (`twilight_zone.py`, `black_smokers.py`, `coral_spawning.py`, `wreck_garden.py`, `whale_shark_swim.py`, `under_the_ice.py`, `jellyfish_drift.py`, `sardine_run.py`, `seagrass_meadow.py`, `mangrove_nursery.py`). The `games-game-night` collection, games at the table, draws with it as well (`game_night.py`, `mahjong.py`, `pool_hall.py`, `backgammon.py`, `dominoes.py`, `go_board.py`, `park_chess.py`, `jigsaw_puzzle.py`, `bowling_alley.py`, `pub_darts.py`). The `saskatchewan` collection, Saskatchewan in September, draws with it as well (`prairie_grain_train.py`, `castle_butte.py`, `athabasca_sand_dunes.py`, `aspen_parkland_elk.py`, `crane_lake_dusk.py`, `saskatoon_bridges.py`, `harvest_moon_combines.py`, `saskatoon_berry_pie.py`, `cypress_hills_lookout.py`, `snow_geese_stubble.py`, `small_town_rink.py`, `salt_lake_float.py`, `churchill_river_canoes.py`, `grasslands_bison_dawn.py`). The `idaho` collection, Idaho in late September, draws with it as well (`bruneau_dunes_stars.py`, `trestle_bike_trail.py`, `redfish_lake.py`, `sheep_mountain_road.py`, `sawtooth_stanley_dawn.py`, `potato_harvest.py`, `craters_of_the_moon.py`, `city_of_rocks.py`, `perrine_bridge_jump.py`, `thousand_springs.py`, `hells_canyon_boat.py`, `silver_town_evening.py`, `creek_hot_spring.py`, `boise_foothills_dusk.py`). The `ontario` collection, Ontario at the turn of October, draws with it as well (`killarney_white_hills.py`, `georgian_bay_grotto.py`, `algonquin_canoe_maples.py`, `ottawa_canal_locks.py`, `market_hall_morning.py`, `agawa_canyon_train.py`, `toronto_streetcar_rain.py`, `island_ferry_skyline.py`, `sleeping_giant.py`, `niagara_grape_harvest.py`, `thousand_islands_cottage.py`, `muskoka_steamer.py`, `kakabeka_falls.py`, `superior_footbridge.py`). The `solar-system` collection, the Sun and its worlds, draws with it as well (`sun_prominence.py`, `venus_surface.py`, `mars_blue_sunset.py`, `jupiter_storm.py`, `saturn_rings.py`, `uranus_tilt.py`, `neptune_triton.py`, `europa_ice.py`, `pluto_heart.py`, `comet_tails.py`). The `vermont` collection, Vermont in mid-October, draws with it as well (`lake_champlain_ferry.py`, `pumpkin_regatta.py`, `mansfield_first_snow.py`, `pancake_griddle.py`, `covered_bridge_brook.py`, `holsteins_red_hill.py`, `maple_dirt_road.py`, `quechee_gorge.py`, `granite_quarry.py`, `notch_road_boulders.py`, `lake_willoughby.py`, `wool_barn_spinning.py`, `cheese_cellar.py`, `burlington_boardwalk.py`). The `new-mexico` collection, New Mexico in October, draws with it as well (`chile_ristras_adobe.py`, `chile_roaster.py`, `bosque_cottonwoods.py`, `rio_grande_gorge.py`, `balloon_glow.py`, `radio_telescopes.py`, `white_sands_dusk.py`, `bisti_badlands_eggs.py`, `carlsbad_big_room.py`, `santa_fe_evening.py`, `sandia_tram_sunset.py`, `organ_mountains_yucca.py`, `ghost_ranch_cliffs.py`, `valles_caldera_elk.py`). The `massachusetts` collection, Massachusetts in October, draws with it as well (`charles_river_rowing.py`, `berkshires_steam.py`, `rockport_red_shack.py`, `stellwagen_humpback.py`, `beacon_hill_gaslight.py`, `chowder_galley.py`, `salem_halloween_street.py`, `cape_cod_dunes_shack.py`, `walden_pond_swimmer.py`, `gloucester_fleet.py`, `plum_island_swallows.py`, `nantucket_cobbles.py`, `gingerbread_cottages.py`, `north_end_bakery.py`). The `south-carolina` collection, South Carolina in November, draws with it as well (`rainbow_row_morning.py`, `congaree_boardwalk.py`, `oyster_roast.py`, `falls_park_bridge.py`, `pawleys_porch_hammock.py`, `sweetgrass_baskets.py`, `shem_creek_dusk.py`, `cape_romain_skimmers.py`, `harbour_bridge_dawn.py`, `edisto_shark_teeth.py`, `fishing_pier_dawn.py`, `table_rock_autumn.py`, `jocassee_waterfall.py`, `boiled_peanut_stand.py`). The `galaxies` collection, galaxies, nebulae and a black hole, draws with it as well (`black_hole_glow.py`, `whirlpool_galaxy.py`, `andromeda_galaxy.py`, `sombrero_galaxy.py`, `ring_nebula.py`, `orion_nebula.py`, `eagle_nebula_pillars.py`, `antennae_galaxies.py`, `home_galaxy.py`, `crab_nebula.py`). The `united-kingdom` collection, the United Kingdom in January, draws with it as well (`cairngorm_reindeer.py`, `giants_causeway.py`, `cotswold_frost.py`, `stonehenge_frost.py`, `ribblehead_steam.py`, `tower_bridge_dawn.py`, `aberystwyth_starlings.py`, `chippy_seafront.py`, `tobermory_front.py`, `whitby_harbour.py`, `hadrians_wall.py`, `st_michaels_mount.py`, `blakeney_seals.py`, `eryri_ponies.py`). The `arkansas` collection, Arkansas in November, draws with it as well (`hawksbill_crag.py`, `diamond_field_diggers.py`, `flooded_timber_mallards.py`, `buffalo_river_bluffs.py`, `boxley_elk_mist.py`, `dulcimer_maker.py`, `hot_springs_bathhouses.py`, `cedar_falls_petit_jean.py`, `ouachita_sunrise_drive.py`, `war_eagle_mill.py`, `eureka_springs_steps.py`, `catfish_supper.py`, `blanchard_caverns.py`, `little_rock_bridges.py`). The `japan` collection, Japan at blossom time, with two scenes in snow, draws with it as well (`himeji_blossom.py`, `nara_deer.py`, `rapeseed_train.py`, `kiso_post_town.py`, `ueno_picnic.py`, `firefly_squid.py`, `fukuoka_stalls.py`, `sakurajima_ferry.py`, `kenrokuen_pine.py`, `yoshino_mountain.py`, `shimanami_bridges.py`, `snow_monkey_pool.py`, `ginzan_gaslight.py`, `sweet_maker.py`). The `alabama` collection, Alabama in November, draws with it as well (`eastern_shore_sunset.py`, `pecan_harvest.py`, `little_river_canyon.py`, `walls_of_jericho.py`, `sloss_furnaces_dusk.py`, `muscle_shoals_session.py`, `bon_secour_pelicans.py`, `orange_beach_dolphins.py`, `huntsville_overlook.py`, `satsuma_grove.py`, `pinhoti_ridge.py`, `bayou_la_batre_boatyard.py`, `cheaha_tower.py`, `guntersville_fog.py`). The `germany` collection, Germany at the end of winter, draws with it as well (`rose_monday.py`, `rhine_castle.py`, `bastei_fog.py`, `brocken_steam.py`, `partnach_torches.py`, `speicherstadt_dusk.py`, `cuckoo_clock_bench.py`, `hallig_storm_tide.py`, `oberbaum_bridge.py`, `rothenburg_snow.py`, `ruegen_chalk.py`, `moselle_loop.py`, `spreewald_punt.py`, `koenigssee_echo.py`). The `pennsylvania` collection, Pennsylvania in December, draws with it as well (`pine_creek_gorge_snow.py`, `elfreths_alley_snow.py`, `cheesesteak_griddle.py`, `boathouse_row_lights.py`, `duquesne_incline_snow.py`, `lehigh_gorge_train.py`, `kinzua_skywalk.py`, `hex_sign_barns.py`, `ohiopyle_falls.py`, `three_sisters_bridges.py`, `water_gap_eagles.py`, `rockville_bridge_snow.py`, `pretzel_bakery.py`, `italian_market_fires.py`). The `illinois` collection, Illinois in December, draws with it as well (`lakefront_sea_smoke.py`, `galena_snow.py`, `deep_dish_pizza.py`, `chicago_river_snow.py`, `starved_rock_eagles.py`, `garfield_conservatory.py`, `union_station_hall.py`, `hot_dog_stand.py`, `skyline_from_the_point.py`, `lakefront_skiers.py`, `frozen_harbour.py`, `shawnee_bluffs.py`, `two_rivers_meet.py`, `cultural_center_dome.py`). The `new-hampshire` collection, New Hampshire in December, draws with it as well (`swift_river_ledges.py`, `mount_washington_rime.py`, `mountain_train_snow.py`, `amoskeag_mills_snow.py`, `portsmouth_market_square.py`, `monadnock_summit.py`, `rye_winter_surf.py`, `snowy_owl_marsh.py`, `winnipesaukee_overlook.py`, `cathedral_ledge_view.py`, `franconia_ridge_winter.py`, `moose_alley_snow.py`, `presidential_alpenglow.py`, `general_store_stove.py`). The `north-dakota` collection, North Dakota in January, draws with it as well (`ground_blizzard_plough.py`, `winter_sunflowers.py`, `wind_canyon_horses.py`, `dike_sledding.py`, `curling_night.py`, `knoephla_soup.py`, `ice_house_perch.py`, `cannonball_concretions.py`, `sun_dogs_farm.py`, `sharptail_snow_roost.py`, `lefse_griddle.py`, `turtle_mountain_trail.py`, `sugar_beet_piles.py`, `capitol_tower_snow.py`). The `australia` collection, Australia in January, draws with it as well (`kangaroo_beach.py`, `road_train.py`, `kakadu_storm.py`, `cradle_mountain_wombat.py`, `ocean_pool.py`, `penguin_parade.py`, `harbour_bridge_ferry.py`, `whitehaven_sandbars.py`, `bathing_boxes.py`, `country_cricket.py`, `murray_red_gums.py`, `laneway_coffee.py`, `opal_town.py`, `daintree_cassowary.py`) |
| `summer/` | Summer Begins, one small happy moment of the first week of summer in each design: `summer_kit.py`, what they share (summer skies and colour ramps, the light and dark clock pairs, outlined people and sprites, curves, discs and thick lines, poses held on even frames, one palette for both versions, and the text, blink, flicker, flash and loop-seam checks), and one script per design (`midsummer.py`, `ice_cream_truck.py`, `lemonade_stand.py`, `campfire_night.py`, `pool_day.py`, `summer_storm.py`). `tunes/` holds each design's tune. The `summer-begins` collection |
| `alaska/` | Alaska, a landscape in each design, in midsummer except `musk_oxen.py` (deep winter): `alaska_kit.py`, what they share (skies, snow, spruce, water and foam ramps, the light and dark clock pairs, far ranges, spruces, still and falling water, mist, spray, small animals placed whole, one palette for both versions, and the text, blink, flicker, flash and loop-seam checks), and one script per design (`salmon_falls.py`, `floatplane.py`, `moose_fireweed.py`, `bald_eagle.py`, `puffins.py`, `humpback_breach.py`, `ice_cave.py`, `caribou_crossing.py`, `inlet_train.py`, `stilt_town.py`, `fishing_fleet.py`, `great_peak.py`, `orca_pod.py`, `braided_river.py`, `musk_oxen.py`, `gold_rush_street.py`, `glacier_calving.py`). `tunes/` holds each design's tune. The `alaska` collection |
| `seasonal/spring/` | `spring.py`, `summer.py`, `easter.py`, `st_patricks.py`, their `lib.py`, and `analyze.py` |
| `seasonal/autumn/` | `autumn.py`, `halloween.py`, `independence_day.py` (`@fourth-of-july`), `thanksgiving.py`, their `lib.py`, `burst.py` (firework bursts) and `sheet.py` |
| `seasonal/winter/` | `winter.py`, `new_year.py`, `valentines.py`, their `lib.py`, and `analyze.py` |
| `seasonal/art/seasonal_art.py` | The art versions of the eleven seasonal faces, drawn over the finished faces |

The Holiday Hearth (`@fireplace`) is drawn by the CLI itself and has no
generator.

## Where output goes

Everything goes to `designs/build/` (ignored by git), or to `$PIXOO_DESIGNS`
when that is set. Each design gets a folder named after it:

```
designs/build/alpine-lake/
  scene.json        the clock face
  meta.json         title, category, description, clock and date colours
  preview.png  preview.gif  preview-grid.png
  art/scene.json    the art version
  art/meta.json
  art/preview.png  art/preview.gif  art/preview-grid.png
```

Some kits add review images beside these (`zoom.png`, `strip.png`). A
seasonal face folder has `scene.json` and `layout.json` (the layer groups
`analyze.py` reads) but no `meta.json`: its title is in `export.py`. The
Fourth of July folder is `independence-day/`.

Zooms, review sheets and other throwaway files go to `pixoo-designs/` in the
system temporary directory.

## Regenerate the designs

```sh
python3 designs/tools/regenerate.py                      # every design
python3 designs/tools/regenerate.py alpine-lake spring   # some of them
python3 designs/tools/regenerate.py --check              # every design, then compare
python3 designs/tools/regenerate.py --check-only         # compare what is already built
```

`--check` compares each face and art version, named and opened as
`export.py` does it, with the scene in `src/render/scenes/`, and lists any that
differ and how.
Names are those of `pixoo show @<name>`. Generators run in parallel (`-j N`
sets how many); `-v` prints each one's report.

To run one generator by hand and read its report (layer roles, `pixoo check`,
clock and date contrast):

```sh
python3 designs/tools/landscape/alpine_lake.py
python3 designs/tools/seasonal/spring/spring.py
python3 designs/tools/seasonal/art/seasonal_art.py spring   # after its face
```

## Review a design

```sh
python3 designs/tools/landscape/review.py alpine-lake            # face and art, frames 0 and 8, at 4x
python3 designs/tools/landscape/sheet.py out.png alpine-lake spring --frame 8
python3 designs/tools/seasonal/autumn/sheet.py designs/build/autumn/scene.json out.png   # every frame
python3 designs/tools/seasonal/spring/analyze.py spring          # spacing checks for a spring-group face
python3 designs/tools/seasonal/winter/analyze.py designs/build/winter/scene.json designs/build/winter/layout.json
python3 designs/tools/landscape/mountains_kit.py alpine-lake 0,8 # 8x zoom of frames 0 and 8
pixoo preview designs/build/alpine-lake/scene.json -o x.png --grid
```

review.py and sheet.py print where they wrote. The kits have more zoom
helpers (`zoom`, `crop_zoom`) to call from Python.

## Make a new design

A landscape design is a script that adds layers to a `landkit.Builder` and
calls `finish()`. The panel draws the clock at y 6 and the date at y 18,
centred, so the face keeps x 12 to 52, y 4 to 24, for sky only; scenery starts
at y 26 there, and the corners may carry a sun, moon or bird above that. The
art version is the same picture with no clock: layers added with `b.art()`
fill that space, and layers added with `only='face'` are left out of it.

Each layer has a role for the spacing checks: `bg` (backdrop), `deco` (a
still object), `anim` (moves; it must keep a pixel clear of every `deco` and
`anim` layer in every frame) or `light`.

Save this as `designs/tools/landscape/quiet_pond.py`:

```python
import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from landkit import Builder, Grid, sprite, anim_sprite, frames_of  # noqa: E402

b = Builder('quiet-pond')

# The pond fills the lower third, darker toward the bottom.
water = Grid()
for y in range(44, 64):
    water.hline(0, 63, y, 'a' if y < 52 else 'b')
b.add(sprite(water, {"a": "#2E6E9E", "b": "#1E4E78"}), 'bg')

# A duck paddles left and right once a loop (16 frames).
def duck(g, k, u):
    x = 24 + round(10 * math.cos(2 * math.pi * u))
    g.blit([".hh.", "bbbb"], x, 41)

b.add(anim_sprite(frames_of(duck), {"h": "#2E7D32", "b": "#8D6E63"}), 'anim')

# The art version only: a moon where the clock sits on the face.
b.art({"type": "circle", "x": 32, "y": 13, "r": 4, "color": "#FFF4C8", "fill": True}, 'deco')

b.finish({"gradient": ["#1B2A55", "#7A98C8"]}, ("#FFFFFF", "#DDE8F8"),
         {"title": "Quiet Pond", "category": "nature",
          "description": "A duck paddles across a still pond at dusk. #pond #pixelart"})
```

```sh
python3 designs/tools/landscape/quiet_pond.py
python3 designs/tools/landscape/review.py quiet-pond
```

It writes `designs/build/quiet-pond/` and prints the spacing checks and
`pixoo check`'s findings for the face and the art version. `pixoo show
designs/build/quiet-pond/scene.json` puts it on a panel.

If the subject comes in late, open the loop on it: `"start": 10` beside the
title makes `export.py` write both versions with frame 10 first and the loop
itself unchanged. A video's cover is often its first frame. The scene in
`designs/build/` keeps the script's own order, so the review pictures still
count from the start of the story. `start` must be a frame of the loop, and
every layer a sprite, still or drawn frame by frame like the duck: other
layers, such as the moon's `circle`, are refused.

The kits add what their collection needed: colour canvases with automatic
legends (`mountains_kit.Canvas`, `coasts_kit.Canvas`), skies and clouds
(`countryside_kit`, `places_kit`), per-pixel painted backdrops
(`water_kit.paint`), canopies and lamplight (`forests_kit`), a room painted
in materials that the fire relights every frame (`hearth_kit`), and builders
with extra checks (`CoastBuilder`, `CBuilder`, `NightBuilder`). The
generators in each collection show them in use.

To build a new design in, add its name to a collection in `MEMBERS` in
`export.py`, then export it as below.

A design not yet in `MEMBERS` is unknown to `regenerate.py`: run its own
script.

## Rebuild the built-in scenes and GIFs

`export.py` exports a design once it is marked finished: a `FINAL` file in
its folder, or `art/FINAL` for a seasonal design. `--final` marks every
design it regenerates.

```sh
python3 designs/tools/regenerate.py --final --check
python3 designs/tools/export.py        # all finished designs; or name some
make build                             # pixoo embeds src/render/scenes when built
```

export.py writes, for each design, `src/render/scenes/<name>.json` and
`<name>-art.json` (minified), `designs/gallery/<name>.gif` and
`<name>-art.gif`, and its entry in `designs/catalogue.json`. It reads the
same output folder as the generators; `--from DIR` reads another, and
`--at HH:MM` sets the time the face GIFs show. A design whose art version is
not finished in that folder keeps the art entry it was last exported with.

Palette keys are single characters, and the scene files are scanned as text
before they are published: keep `@` out of a generator's keys, or a pixel
row can read as an e-mail address (`tests/tracked_content.rs` checks).

The eleven seasonal faces were built in before export.py. It leaves their
scene files as they are and renders their GIFs from the `pixoo` on PATH;
their art versions it exports like any other. After changing a seasonal face
generator, copy `designs/build/<folder>/scene.json` to
`src/render/scenes/<name>.json`, set `"name"` to the template name, and run
`make build` before export.py.
