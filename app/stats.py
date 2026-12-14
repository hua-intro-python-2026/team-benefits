from app.costs import base_amount
from app.filters import applications_with_status
from app.rules import APPROVED

def monthly_total(applications):
    """
    επιστρέφει το συνολικό ποσό που θα δοθεί τον μήνα, για όλες τις approved αιτήσεις μαζί

    για κάθε approved αίτηση, παίρνουμε το ποσό του κάθε παιδιού από την base_amount (costs.py) 
    και τα προσθετουμε όλα μαζί.
    | 1ο παιδί           -> 250€ (FIRST_CHILD)
    | 2ο παιδί          -> 150€ (SECOND_CHILD)
    | 3ο παιδί και μετά  -> 50€  (NEXT_CHILD)
    οι αιτήσεις που είναι pending ή rejected δεν μετράνε.

    - η τιμή "applications" είναι η λίστα με τις αιτήσεις και κάθε αίτηση έχει "number_of_children" και "status" 
    [δέχεται -> λίστα με αιτήσεις, ή κενή λίστα]

    δεν βάλαμε per_child όπως λέει η εκφώνηση, γτ τα ποσά ανά παιδί τα έχουμε ήδη ορίσει 
    ως σταθερές στο costs.py και δεν είναι ίδια για όλα τα παιδιά (εξαρτώνται απο τη σειρά). 


    στο records.py δεν υπάρχουν ηλικίες, οπότε θεωρούμε ότι όλα τα παιδιά μιας approved αίτησης δικαιούνται το επίδομα

    [επιστρέφει  -> float με 2 δεκαδικά, 
       ή         -> 0.0 αν δεν υπάρχει καμία approved αίτηση]
    """
    total = 0.0

    for application in applications_with_status(applications, APPROVED):  # μόνο οι approved αιτήσεις (από το filters.py)    
        for child in range(1, application["number_of_children"] +1):  # το child δηλώνει κάθε φορα τη σειρά του παιδιού π.χ 1ο, 2ο, 3ο κλπ . Επίσης επειδή η range μετράει μέχρι n-1, πρόσθετουμε το +1 για να φτάνει μέχρι και τον τελευταίο αριθμό 
            total += base_amount(child) # χρησιμοποιούμε τη base_amount (από το costs.py) επειδή κάθε σειρά παιδιού έχει διαφορετικό ποσό. Επομένως, για κάθε παιδί προσθέτουμε στο total το αντίστοιχο ποσό, ανάλογα με τη σειρά του 
    return round(total, 2) # επιστρέφει το σύνολο με 2 δεκαδικά







