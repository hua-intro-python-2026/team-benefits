from app.rules import MIN_DISABILITY_PERCENT      # από to 67 και πάνω -> * 1.2
from decimal import Decimal, ROUND_HALF_UP  # για να έχουμε ακριβής στρογγυλοποίηση 

FIRST_CHILD  = 250.00 # ποσό που δικαιούται το 1ο παιδί
SECOND_CHILD = 150.00 # ποσό που δικαιούται το 2ο παιδί
NEXT_CHILD   = 50.00 # ποσό που δικαιούται το 3ο και κάθε επόμενο παιδί
# Προσαύξηση λόγω αναπηρίας τέκνου - UC 11

DISABILITY_MEDIUM_PERCENT = 50   # από to 50 και πάνω -> * 1.1


NO_DISABILITY_MULTIPLIER = 1.0       # κάτω από 50%
MEDIUM_DISABILITY_MULTIPLIER = 1.1   # από 50 έως κάτω από 67%
HIGH_DISABILITY_MULTIPLIER = 1.2     # από 67 έως και 100%

PARENT_DISABILITY_INCREASE = 4000.00   # αύξηση ορίων όταν ο γονέας έχει αναπηρία 67%+

MAX_PERCENT = 100

def base_amount(child_order):
    """Επιστρέφει το βασικό μηνιαίο ποσό επιδόματος για ένα παιδί, ανάλογα με τη σειρά γεννησης του.

    child_order: η θέση του παιδιού στη σειρά γέννησης, μετρώντας μόνο τα παιδιά που δικαιούνται το επίδομα.     

    Ποσά:
    - 1ο παιδί: 250€
    - 2ο παιδί: 150€
    - 3ο και κάθε επόμενο: 50€

    [δέχεται     -> ακέραιο αριθμό] 
    [δεν δέχεται -> αρνητικο, δεκαδικό αριθμό, 0, str] -> βγάζει σφάλμα ValueError
    [Επιστρέφει  -> float με 2 δεκαδικά αριθμό]
    """
    if not isinstance(child_order, int) or isinstance(child_order, bool): # check int
         raise ValueError("Ο αριθμός των παιδιών θα πρέπει να είναι ακέραιος αριθμός")
    
    if child_order < 1: 
        raise ValueError("Ο αριθμός των παιδιών δεν μπορεί να είναι μηδέν ή αρνητικός αριθμός")

    if child_order == 1:
        return FIRST_CHILD
    elif child_order == 2: 
        return SECOND_CHILD
    else:
        return NEXT_CHILD 
    
# UC 11
def disability_bonus(amount,disability_percent):
    """
    - Επιστρέφει το ποσό που δικαιούται κάθε παιδί, προσαυξημένο ανάλογα με το ποσοστό αναπηρίας αν έχει ή όχι 

    - η τιμή "amount" περιλαμβάνει το βασικό ποσό επί τον συντελεστή ηλικίας
    [δέχεται  ακέραιο , δεκαδικό αριθμό] 
    [δεν δέχεται αρνητικο, 0  αριθμό, str] -> βγάζει σφάλμα ValueError
    
    - η τιμή "disability_percent" περιλαμβάνει το ποσοστό αναπηρίας 
     | από 0 έως 50%  (το 50 δεν περιλαμβάνεται)  -> Χ 1 
     | από 50 έως 67% (το 67 δεν περιλαμβάνεται)  -> Χ 1.1 
     | από 67% έως και 100 (μέγιστο 100)          -> Χ 1.2 
     
     [δέχεται  ακέραιο αριθμό, 0] 
     [δεν δέχεται αρνητικο αριθμό, δεκαδικό, str, μεγαλύτερο από 100] -> βγάζει σφάλμα ValueError
     [Επιστρέφει  -> float με 2 δεκαδικά αριθμό]
    """
    # έλεγχος amount να ειναι int & float
    if not isinstance(amount, (int,float)) or isinstance(amount, bool) or amount <= 0:
         raise ValueError("Απαιτείται η καταχώρηση ακέραιου ή δεκαδικού αριθμού γι αυτήν τιμή")

    # έλεγχος να είναι αριθμός int και από 0 έως 100
    if not isinstance(disability_percent, int) or isinstance(disability_percent, bool) or disability_percent < 0 or disability_percent > MAX_PERCENT:
        raise ValueError("Απαιτείται η καταχώρηση ακέραιου αριθμού γι αυτήν τιμή μεταξύ 0-100")
 
    # ποσοστό αναπηρίας επί βαθμού προσαύξησης 
    if disability_percent < DISABILITY_MEDIUM_PERCENT:
        amount_with_disability_bonus = amount * NO_DISABILITY_MULTIPLIER
    elif disability_percent >= DISABILITY_MEDIUM_PERCENT and disability_percent < MIN_DISABILITY_PERCENT :
        amount_with_disability_bonus = amount * MEDIUM_DISABILITY_MULTIPLIER
    else:
        amount_with_disability_bonus = amount * HIGH_DISABILITY_MULTIPLIER

    full_number = Decimal(str(amount_with_disability_bonus))                  # μετατρέπει τον αριθμό σε str ώστε να διαβάζει σωστά όλα τα ψηφία του 
    round_2 = full_number.quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)   # στρογγυλοποιεί διατηρώντας 2 δεκαδικά (το 5 στρογγ. προς τα πάνω)
    return float(round_2) # επιστέφει float



def parent_disability_increase(parent_disability_percent):
    """Επιστρέφει πόσο αυξάνεται κάθε εισοδηματικό όριο λόγω αναπηρίας του γονέα.

    Το ποσό του επιδόματος δεν αλλάζει. Αυξάνεται μόνο το όριο εισοδήματος, επειδή τα έξοδα του γονέα είναι αυξημένα.

    - η τιμή "parent_disability_percent" είναι το ποσοστό αναπηρίας του αιτούντος γονέα.
    [δέχεται     -> ακέραιο  αριθμό  από 0 έως και 100]
    [δεν δέχεται -> αρνητικό, δεκαδικό, μεγαλύτερο από 100, str] -> βγάζει σφάλμα ValueError

    | από 0 έως κάτω από 67%: 0 (καμία αύξηση)
    | από 67 έως και 100%:    4.000 €

    [επιστρέφει  -> float  σε 2 δεκαδικά]
    """
    # έλεγχος ο αριθμός να είναι μεταξύ του 0 έως 100
    if not isinstance(parent_disability_percent, int) or isinstance(parent_disability_percent, bool) or parent_disability_percent < 0 or parent_disability_percent > MAX_PERCENT:
         raise ValueError("Απαιτείται η καταχώρηση ακέραιου αριθμού γι αυτήν τιμή μεταξύ 0-100")

    
    if parent_disability_percent >= MIN_DISABILITY_PERCENT:
        return PARENT_DISABILITY_INCREASE 
    return 0.0
