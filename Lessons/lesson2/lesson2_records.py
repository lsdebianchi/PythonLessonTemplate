# Lesson 2, part 2: The records audit
# The clinic wants to share last month's ward notes with a university for research.
# First they need some numbers. Then every patient must be made anonymous.
# The notes are in ward_notes.txt, in this same folder.


# --- Opening the file ---

# Read the whole file into one variable.
# Print the first 500 characters, to see what it looks like.
# (If you get a strange error about decoding, look up file encodings.)


# --- First numbers ---

# How many characters are in the file?
# How many lines?
# How many words?
# How many notes? (Each note starts with "NOTE")


# --- What's going on in the ward? ---

# How many times does "fever" appear?
# And "Fever"? And "FEVER"? Find a way to count all of them at once.
# Do the same for "pain", "antibiotic" and "discharged".
# Which one is mentioned the most? Print a little report.


# --- Words ---

# How many different words are there?
# What's the longest word in the notes?
# What's the average word length? Round it to 1 decimal.
# Some "words" look strange (with commas or dots stuck to them). Why?


# --- Who signed? ---

# Find where the first mention of "Dr. Okafor" is.
# Print the 100 characters around it.
# How many notes did each doctor sign? (Dr. Okafor, Dr. Lindqvist, Dr. Haddad)
# Note whether Dr. Haddad signed more notes than Dr. Lindqvist.


# --- Anonymizing ---

# The patients are: Maria Rossi, Tom Keller, Aisha Benali, Pieter de Vries, Lena Park.
# Replace every patient's full name with "[PATIENT]".
# Did that catch everything? Search for "Keller" and "Rossi" in the result.
# Replace the last names on their own too.
# Look again at the text: did you break a word that wasn't a name? (look for "Kellerman")
# Fix it.


# --- Phone numbers ---

# Every phone number in the notes starts with "+41".
# How many are there?
# Replace the "+41" part with "[PHONE]". Is the number really hidden? Why not?
# (Hiding them properly needs loops or patterns. We'll get there.)


# --- Saving ---

# Save the anonymized text into a new file: ward_notes_REDACTED.txt
# Open it in VS Code and check it by eye.


# --- The audit report ---

# Print a summary, something like:
#
#   ======= WARD NOTES AUDIT =======
#   Notes:            24
#   Words:            930
#   Fever mentions:   15
#   Most active doc:  Dr. Okafor
#   Names redacted:   34
#   ================================
#
# Bonus: how many characters shorter (or longer) is the redacted file?
