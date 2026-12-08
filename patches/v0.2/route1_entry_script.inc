@ Asterra v0.2 — Optional Route 1 entry flavor script
@ To be attached to the Route 1 map transition or entry warp.

Asterra_OnTransition_Route1Entry:
	goto_if_unset FLAG_ASTERRA_ROUTE1_ENTRY_SEEN, Asterra_ShowRoute1Entry
	end

Asterra_ShowRoute1Entry:
	msgbox Asterra_Text_Route1Entry, MSGBOX_DEFAULT
	closemessage
	setflag FLAG_ASTERRA_ROUTE1_ENTRY_SEEN
	end

@ FLAG_ASTERRA_ROUTE1_ENTRY_SEEN prevents repeat on re-entry.
@ Text defined in asterra_opening_dialogues.inc
