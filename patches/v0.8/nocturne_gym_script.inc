// patches/v0.8/nocturne_gym_script.inc
// Stub for Nocturne Hollow Gym (Vesper Night) battle and post-battle.
// Intended for overlay injection into pret/pokefirered map scripts.

// Pre-battle
msgbox nocturne_gym_pre_battle
// Battle setup (flag check for already beaten, etc.)
// trainerbattle TRAINER_VESPER_NIGHT, 0, nocturne_gym_post_battle

// Post-battle
msgbox nocturne_gym_post_battle
// setflag FLAG_BADGE_NOCTURNE
// setflag FLAG_ARTIFACT_FRAGMENT_3
// giveitem or set story flag as needed
// end

// Dialogue strings (to be integrated)
// nocturne_gym_pre_battle: "The shadows of the Eclipse are not your enemy..."
// nocturne_gym_post_battle: "Impressive. The Nocturne Badge is yours..."
