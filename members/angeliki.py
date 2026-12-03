"""
The file uses variables and f-strings to print three lines:

your name;
your background before this MSc;
one thing you would like to be able to build after this course.
Run it with python members/<yourname>.py before you open the pull request.
"""

name = "Αγγελική"
bachelor = "Δημόσιας Διοίκησης"
field = "Οικονομικά"
master = "'Ψηφιακές Υπηρεσίες Υγείας και Αναλυτική'"
job = "Cosmos"
target = "εφαρμογές ή πλατφόρμες για τον δημόσιο τομέα"

print("------------------------------------")
print(f"Καλησπέρα, ονομάζομαι {name}.")
print("------------------------------------")
print(f"""Όσον αφορά το ακαδημαϊκό μου υπόβαθρο, είμαι απόφοιτη του Τμήματος {bachelor} με ειδίκευση στα {field} 
και παράλληλα κατέχω Μεταπτυχιακό Δίπλωμα με τίτλο {master}. \n
Τον τελευταίο χρόνο εργάζομαι σε μία εταιρεία πληροφορικής που ονομάζεται {job}.""")
print("------------------------------------")
print(f"Στόχος μου είναι να μπορώ να συμμετέχω σε μία ομάδα που υλοποιεί {target}, συμβάλλοντας ενεργά στην ανάπτυξή τους.")
print("------------------------------------")



