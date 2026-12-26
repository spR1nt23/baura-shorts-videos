# Vice City Daily - 2026-12-27.  scene: (draw fn, title line1, line2, accent, vo)
def S(fn, a, b, acc, vo, hold=0): return {"type": "g", "fn": fn, "t": (a, b), "acc": acc, "vo": vo, "hold": hold}
SHORTS = {
 "short1": {"scenes": [
  S("signs_hook", "THESE SIGNS", "HIDE A WORD", "yellow", "These *broken signs* in GTA 6 are hiding a *word*."),
  S("plaza", "PANOS PLAZA", "VICE CITY", "pink", "They're around *Panos Plaza*, in Vice City."),
  S("signs_seven", "7 NEON SIGNS", "ALL FAULTY?", "blue", "At night, *seven* neon signs flicker, like they're *faulty*."),
  S("loupe", "ONLY ONE", "LETTER BLINKS", "orange", "But look closer. On each sign, just *one letter* blinks."),
  S("slots", "PUT THEM", "TOGETHER", "green", "Put all *seven* together, and they spell:"),
  S("consume", "THE HIDDEN", "WORD", "pink", "*Consume.*", 1.1),
  S("glasses", "THEY LIVE", "1988 MOVIE", "yellow", "Players link it to *They Live*, a movie where *sunglasses* reveal secret *orders* hidden in ads."),
  S("theory", "ROCKSTAR", "HASN'T SAID", "orange", "*Rockstar* hasn't confirmed it."),
  S("signs_end", "HOW MANY TIMES", "DID YOU PASS?", "yellow", "So how many times did you walk past *these broken signs*?"),
 ]},
 "short2": {"scenes": [
  S("hotel_hook", "THIS HOTEL", "IS HAUNTED", "yellow", "This boarded-up *hotel* in GTA 6 is *haunted*."),
  S("hotel_front", "MARBELLE HOTEL", "CROSSTOWN", "orange", "It's the *Marbelle*, in Crosstown, Vice City. The front is *locked*."),
  S("backdoor", "BUT THE", "BACK DOOR...", "green", "But the *back door* isn't."),
  S("stairs", "THEN THE", "LIGHTS DIE", "pink", "Climb the stairs, and the *lights die*.", 0.3),
  S("walls", "LOOK AT", "THE WALLS", "purple", "Creepy *drawings* appear on the walls."),
  S("note", "THE ROOF NOTE", "HIDES A CODE", "yellow", "On the roof, a *note* hides a code: *{955214.|nine_five_five,_two_one_four.}*"),
  S("fog", "THEN COMES", "THE FOG", "blue", "Then *fog* swallows the city.", 0.3),
  S("fogstreet", "IT FOLLOWS", "YOU OUTSIDE", "pink", "Guides say it even *follows you* outside,"),
  S("safe", "UNTIL YOU OPEN", "THIS SAFE", "green", "until you open the *safe* downstairs."),
  S("lamp", "SILENT HILL", "TRIBUTE?", "orange", "Players call it a *Silent Hill* tribute."),
  S("hotel_end", "WOULD YOU", "GO IN ALONE?", "yellow", "So, would you go in *alone*?"),
 ]},
 "short3": {"scenes": [
  S("pizza_hook", "WHY IS THERE", "A PIZZA HERE?", "yellow", "Why is there a *pizza* on this *roof* in GTA 6?"),
  S("street", "AMBROSIA", "GREEN HOUSE", "green", "It's in *Ambrosia*, on a *green house* west of the gun store."),
  S("pizza_close", "NO MISSION", "NO REWARD", "pink", "No *mission*. No *reward*. Just a pizza."),
  S("drive", "NOW DRIVE", "TO CAPRI", "orange", "Now drive to *Azalea Street*, in Capri."),
  S("tent", "A HOUSE", "UNDER A TENT", "blue", "This house is *wrapped* in a pest control *tent*."),
  S("both", "SEE THE", "CONNECTION?", "yellow", "*See it* yet?", 0.5),
  S("bb", "PLAYERS SAY:", "BREAKING BAD", "green", "Players say both point to *Breaking Bad*."),
  S("throw", "HE THREW IT", "ON HIS ROOF", "orange", "Walter White famously threw a *pizza* on his own roof,"),
  S("lab", "AND HID A LAB", "IN TENTS", "green", "and hid his *lab* inside *tented houses*."),
  S("pizza_end", "DID YOU SPOT", "THE PIZZA?", "yellow", "So, did you ever look *up* and spot *this pizza*?"),
 ]},
}
LONG = {"scenes": []}
