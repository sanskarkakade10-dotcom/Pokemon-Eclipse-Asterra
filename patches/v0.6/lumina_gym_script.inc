# Lumina Rest Gym — script template (v0.6)
# Inject into pret map events for Lumina Rest Gym interior.
# Assumes FLAG_UMBRA_RUINS_EVENT has been set.

LuminaGym_Event:
    lockall
    msgbox Aria_PreBattle, MSGBOX_DEFAULT
    trainerbattle_single TRAINER_ARIA_LUMEN, Aria_LoseText, 0, LuminaGym_PostBattle
    end

LuminaGym_PostBattle:
    msgbox Aria_PostBattle, MSGBOX_DEFAULT
    giveitem ITEM_TM34, 1  @ Thunder Wave or similar
    setflag FLAG_BADGE_LUMINA
    setflag FLAG_VISITED_LUMINA_GYM
    msgbox Aria_ArtifactNote, MSGBOX_DEFAULT
    releaseall
    end

Aria_PreBattle:
    .string "The residual Eclipse energy from the ruins is reacting with my Electric Pokémon.\nShow me your strength!"

Aria_LoseText:
    .string "Your team adapted well to the surge."

Aria_PostBattle:
    .string "You earned the Lumina Badge.\nThe light of Asterra still shines."

Aria_ArtifactNote:
    .string "Take these readings. The Artifact fragment is only the beginning.\nTeam Umbra will seek the Core."
