# Vice City Daily - 2026-12-28.  scene: (draw fn, title line1, line2, accent, vo) ; çizimler: gart_1228.py ; {ekran|okunuş}
def S(fn, a, b, acc, vo, hold=0): return {"type": "g", "fn": fn, "t": (a, b), "acc": acc, "vo": vo, "hold": hold}
SHORTS = {
 "short1": {"scenes": [
  S("crab_hook", "A GIANT CRAB", "IS HIDING HERE", "yellow", "There's a *giant crab* hiding in GTA 6."),
  S("outpost", "PELICAN VALLEY", "OUTPOST", "green", "It's at an abandoned *research lab*, deep in Pelican Valley."),
  S("breaker", "FLIP THE", "BREAKER", "orange", "Flip the *breaker* outside to bring the *power* back."),
  S("computer", "THE PASSWORD", "IS CLEAVES", "blue", "Then log in to the *computer*. The password is *{CLEAVES.|cleaves.}*"),
  S("crab_attack", "NOW TRY", "TO LEAVE...", "pink", "Now try to *leave*.", 0.9),
  S("crab_grab", "YOU CAN'T", "KILL IT", "orange", "You can't *kill* it. Just break *free*."),
  S("crabsafe", "OPEN THE SAFE", "0072", "green", "Next, the *safe*. The code is *{0072.|zero_zero,_seven_two.}*"),
  S("boathouse", "THE BOATHOUSE", "0212", "blue", "Then the *boathouse*, on the dock: *{0212.|zero_two,_one_two.}*"),
  S("prize", "THE CRABSHACK", "ONE OF A KIND", "yellow", "Inside is *cash*, and a unique gun called the *Crabshack*."),
  S("crab_end", "WOULD YOU", "GO BACK?", "pink", "So, would you go back in there, knowing..."),
 ]},
 "short2": {"scenes": [
  S("mandy_hook", "IS SHE", "A KILLER?", "yellow", "Is your *neighbor* in GTA 6 a *killer*?"),
  S("mandy_house", "MEET MANDY", "KEY LENTO", "pink", "This is *Mandy*. She lives near *Jason*, in Key Lento."),
  S("pipework", "THE MISSION", "PIPEWORK", "blue", "In the mission *Pipework*, you unclog her *sink*."),
  S("finger", "WHAT IS", "THAT?!", "orange", "And what comes out looks like a *finger*.", 0.4),
  S("snatch", "SHE GRABS IT", "AND HIDES IT", "pink", "She *grabs* it, and *hides* it."),
  S("trunk", "THEN CHECK", "HER TRUNK", "green", "Players say her *trunk* has a cleaver and *duct tape*."),
  S("mop", "AT NIGHT", "SHE CLEANS", "purple", "And at night, she's reportedly caught cleaning up *blood*."),
  S("mtheory", "FAN THEORY", "NOT CONFIRMED", "orange", "It's just a *theory*. Rockstar hasn't *confirmed* it."),
  S("mandy_end", "TRUST HER", "OR RUN?", "yellow", "But be honest. Would you *trust* her?"),
 ]},
 "short3": {"scenes": [
  S("rv_hook", "THIS OLD RV", "HIDES A BUNKER", "yellow", "This old *RV* in GTA 6 is hiding a *bunker*."),
  S("rv_map", "BALSERO", "BY THE GUN RANGE", "green", "It's in *Balsero*, southwest of the *Griffin* gun range."),
  S("rv_antennas", "COVERED IN", "ANTENNAS", "blue", "Look for the one covered in *antennas* and satellite dishes."),
  S("hatch", "CHECK", "THE FLOOR", "orange", "Go inside, and check the *floor*. There's a *hatch*."),
  S("ladder", "CLIMB DOWN", "NO CODE", "green", "No *code* needed. Just climb *down*."),
  S("armory", "A SECRET", "ARMORY", "pink", "It's a secret *armory*,"),
  S("type9", "CONSPIRACIST", "TYPE 9", "purple", "with a unique gun, the *{Conspiracist|conspiracist}* {Type|type} {9,|nine,}"),
  S("launcher", "FREE ROCKET", "LAUNCHER", "yellow", "and a *free* rocket *launcher*."),
  S("price", "STORE PRICE", "$16,000", "orange", "In stores, players say that costs *{$16,000.|sixteen_thousand_dollars.}*"),
  S("sealed", "HATCH SHUT?", "DO THIS FIRST", "blue", "Hatch still shut? Guides say finish *Building a Life* first."),
  S("rv_end", "DID YOU", "DRIVE PAST IT?", "yellow", "So, did you drive right *past* it?"),
 ]},
}
LONG = {"scenes": []}
PILL = {"short2": "THEORY"}
