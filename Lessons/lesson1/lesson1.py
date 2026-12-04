# Lesson 1: The cargo ship
# You're the new quartermaster of the "Salty Gull". Time to do the paperwork.


# --- The ship ---

# Note the ship's name.
# Note that the ship can carry at most 12000 kg.
# Note that the crew is 14 people.
# Print a line introducing the ship.


# --- Loading the cargo ---

# Note that we're loading 3000 kg of rum.
# Note that we're loading 4500 kg of salted fish.
# Note that we're loading 2750.5 kg of spices.
# What's the total weight? Print it.
# Check what type each of the weights is. Why is one different?


# --- Can we sail? ---

# Note whether the ship is overloaded.
# Note how many kg of space are left.
# Print both.


# --- Late delivery ---

# The dock manager hands you a note: "1250" kg of cannonballs.
# (It's written on paper, so note it exactly as text.)
# Add it to the total weight. What happens?
# Fix it, and update the total weight.
# Are we overloaded now?


# --- Sharing the rum ---

# The rum comes in barrels of 160 kg.
# How many full barrels do we have?
# How many kg are left over in the half-empty barrel?
# Each sailor gets the same number of full barrels for the voyage. How many each?


# --- The voyage ---

# The trip is 2380 km. The ship sails at 18.5 km/h.
# How many hours will it take? Round it to 1 decimal.
# How many full days and leftover hours is that?
# Print it as something like "about 5 days and 8 hours".


# --- Supplies ---

# Each sailor needs 2.5 L of water per day.
# How much water for the whole crew for the whole trip? (use full days, plus one for safety)
# We have 600 L on board. Note whether that's enough.
# Note whether we have enough water AND aren't overloaded. That's our "ready to sail".


# --- Money ---

# Rum sells at 4.20 per kg, fish at 1.15, spices at 12.80.
# What's the cargo worth in total?
# The captain takes 15%, the rest is split equally among the crew.
# How much does each sailor get? Print it with 2 decimals.


# --- Surprise inspection ---

# The harbour inspector reads the logbook out loud. Note what he says, as text:
#   crew: "14", fish weight: "4500.0", rum: "lots"
# Turn each one into a number. Which ones work? Which ones crash, and why?
# (Comment out the lines that crash once you've read the error.)
# Turn "4500.0" into a whole number.


# --- Odd truths ---

# Does a ship with 0 crew count as "true" or "false"? What about a cargo name that's empty?
# Find out what True + True gives. Why?


# --- The manifest ---

# Print a clean manifest for the harbour office, something like:
#
#   ===== SALTY GULL =====
#   Rum ......... 3000 kg
#   Fish ........ 4500 kg
#   Spices ...... 2750.5 kg
#   Cannonballs . 1250 kg
#   ----------------------
#   Total ....... 11500.5 kg  (95.8% full)
#   Ready to sail: True
#   Voyage value: 52,981.40
