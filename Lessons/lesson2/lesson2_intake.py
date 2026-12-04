# Lesson 2, part 1: The intake desk
# You're building the check-in tool for the St. Brigid Clinic.
# Patients type their own details, and patients type things... creatively.


# --- Check-in ---

# Ask the patient for their first name.
# Ask for their last name.
# Ask for their year of birth.
# Ask what brings them in today.
# Print everything back, to see exactly what they typed.
# (Try typing "  mARIA  " as a first name. What do you notice?)


# --- Cleaning up ---

# Remove the extra spaces around every answer.
# Make the names look like proper names: "Maria", not "mARIA".
# Print the cleaned-up full name.


# --- The patient ID ---

# Build an ID from: the first 3 letters of the last name in capitals,
# the first letter of the first name, and the year of birth.
#   Maria Rossi, 1987  ->  ROSM1987
# Print it.


# --- The wristband ---

# Print a wristband label: last name in capitals, a comma, then the first name.
#   ROSSI, Maria
# How many characters long is it? The printer only fits 20.
# Note whether the label fits.


# --- Age check ---

# Note the current year.
# Calculate the patient's age. (What type does the year of birth have right now?)
# Note whether the patient is a minor.
# Note whether the patient is 65 or older.


# --- Triage keywords ---

# Turn the reason for the visit into lowercase.
# Note whether it mentions "chest".
# Note whether it mentions "breath".
# Note whether it mentions "fever".
# Note whether the patient is urgent: chest OR breath.
# Print the urgency.


# --- Email for the portal ---

# The clinic portal login is: firstname.lastname@stbrigid.org, all lowercase.
# What happens with a last name like "De Luca" or "O'Brien"? Fix it so there are no spaces.
# Print it.


# --- A little privacy ---

# On the waiting room screen, show only the first letter of the first name,
# a dot, and the last name. Hide the rest of the last name with stars, keeping the length.
#   M. R****
# Print it.


# --- Short summary ---

# Print only the first 30 characters of the reason for the visit, followed by "...".
# What happens if the reason was shorter than 30 characters?


# --- The intake card ---

# Print a clean card, something like:
#
#   ========== ST. BRIGID CLINIC ==========
#   Patient:   ROSSI, Maria
#   ID:        ROSM1987
#   Age:       39
#   Portal:    maria.rossi@stbrigid.org
#   Reason:    sharp pain in my chest sin...
#   Urgent:    True
#   =======================================
#
# Bonus: center the clinic name in the top line, whatever its length.
