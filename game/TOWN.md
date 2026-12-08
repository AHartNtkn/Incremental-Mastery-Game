# Towns

**How a town is stored.** A subject's town is a folder of its own, split so that one person can design a building, its art and the art of all its upgrades by working in that building's folder alone. Every building and every upgrade has its own art, as PNG images, never written into a data file.

**What's in the folder.** One file says where each building's plot stands. One lists the monuments and each one's puzzle. Each building has a folder with its list of upgrades, its image and one image per upgrade. A last folder holds the ground and the other art that isn't a building.

**Upgrade art fits its building.** Each upgrade's image is made to line up with its building's image and is laid over it, in the order the upgrades were bought.

**Placing new plots.** When the skill graph changes, a tool removes the plots of skills that are gone and puts each new one on the free spot nearest the buildings of the skills it contains. It never moves a plot that's already placed.

**Placeholders.** Anything a town hasn't drawn yet comes from shared placeholder art. So a new subject can be played before its town is drawn, and the game reports how many buildings are still placeholders.
