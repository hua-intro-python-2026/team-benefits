
from datetime import date

#σταθερές
LARGE_FAMILY_INCREASE_PER_CHILD = 3000.00 # προσαύξηση ορίου εισοδήματος ανα παιδι (μετράει απο το 3ο και πάνω) -> def large_family_increase(eligible_children)
VALID_INCOME_FACTORS = (1.0, 0.8, 0.5, 0.0) # επιτρεπόμενοι συντελεστές εισοδήματος -> χρησιμοποιήθηκε: def passes_income_check(final_factor) + def apply_medical_exception(factor, medical_exception)

# status μιας αίτησης 
APPROVED = "approved"
PENDING = "pending"
REJECTED = "rejected"

# χρησιμοποιήθηκε -> def income_factor(family_type, annual_income, limit_increase):
SINGLE_LIMIT_FULL = 17000.00 # εισ. οριο μονογονεικής οικογένειας (Χ 1)
SINGLE_LIMIT_08   = 20000.00  # εισ. οριο μονογονεικής οικογένειας (Χ 0.8)
SINGLE_LIMIT_05   = 22000.00 # εισ. οριο μονογονεικής οικογένειας (Χ 0.5)

TWO_PARENTS_LIMIT_FULL = 25000.00 # εισ. οριο δύο γονέων  (Χ 1)
TWO_PARENTS_LIMIT_08   = 30000.00 # εισ. οριο δύο γονέων  (Χ 0.8)
TWO_PARENTS_LIMIT_05   = 33000.00 # εισ. οριο δύο γονέων  (Χ 0.5)

# Όρια ηλικίας σε μήνες -> def age_factor(birth_date, is_student, disability_percent, submission_date=None)
MIN_AGE_MONTHS = 1               # κάτω από 1 μήνα -> δεν δικαιούται
MAX_AGE_FULL_BENEFITS = 18 * 12  # κάτω από 18 ετών -> ολόκληρο το ποσό
MAX_AGE_HALF_BENEFITS = 26 * 12   # κάτω από 26 ετών -> το μισό, υπό προϋπόθεση

# Ελάχιστο ποσοστό αναπηρίας για το επίδομα στις ηλικίες 18–25
MIN_DISABILITY_PERCENT = 67

#use case 07
def age_factor(birth_date, is_student, disability_percent, submission_date=None): # την ημ. υποβολής την κάνουμε προαιρετιική, ώστε να συμπληρώνεται χειροκίνητα στα τεστ, και να την τραβάει απ ευθειας η εφαρμογη από date.today()
    """
    παίρνει στοιχεία για το κάθε παιδί και επιστρέφει έναν αριθμό που θα πολλαπλασιαστεί αργότερα με το βασικό ποσό της base_amount.
    
    - η τιμή "birth_date" είναι η ημερομηνία γέννησης του παιδιού
    [δέχεται     -> ημερομηνία (date), όχι μεταγενέστερη του submission_date]
    [δεν δέχεται -> οτιδήποτε άλλο] -> βγάζει σφάλμα ValueError

    - η τιμή "submission_date" είναι η ημερομηνία υποβολής της αίτησης
    Είναι προαιρετική, αν δεν δοθεί, χρησιμοποιείται η σημερινή ημερομηνία.

    [δέχεται     -> ημερομηνία (date) ή Null]
    [δεν δέχεται -> οτιδήποτε άλλο] -> βγάζει σφάλμα ValueError

    | κάτω 1 μηνών                                         -> δεν δικαιούται (χ 0.0)
    | από 1 μηνών έως 18 χρονων (το 18 δεν περιλαμβάνεται) -> ολοκληρο το ποσό (Χ 1)
    | από 18 εως 26 (το 26 δεν περιλαμβανεται)             ->  δικαιουται το μισό ΜΟΝΟ αν σπουδαζει  ή εχει αναπηρια 67% και ανω (Χ 0.5) , αλλιως δεν δικαιουται (χ 0.0)
    | απο 26 και πανω                                      -> δεν δικαιουται (χ 0.0)

        Οι τιμές is_student και disability_percent γινονται ελεγχο σε αυτο το σταδιο μόνο για τις ηλικιες 18-26 (το 26 δεν περιλαμβαννεται) 

    - η τιμή "is_student" είναι True αν το παιδί είναι ενεργός φοιτητής, αλλιώς False.
    [δέχεται     -> True ή False]
    [δεν δέχεται -> οτιδήποτε άλλο] -> βγάζει σφάλμα ValueError

    - η τιμή "disability_percent" δηλώνει το ποσοστό αναπηρίας. TRUE όταν  η τιμή ειναι 67% εως και 100%. 
    [δέχεται     -> ακέραιο αριθμό από 0 έως και 100]
    [δεν δέχεται -> αρνητικο, δεκαδικό, μεγαλύτερο από 100, str] -> βγάζει σφάλμα ValueError

    [επιστρέφει  -> float: 1.0, 0.5 ή 0.0]
    """

        # Έλεγχος αν ειναι boolean    
    if not isinstance(is_student, bool):
        raise ValueError("Επιτρέπεται μόνο 'True' - 'False'")
     
     # Έλεγχος αν ειναι από 0-100
    if not isinstance(disability_percent, int) or disability_percent > 100 or disability_percent < 0:
        raise ValueError("Επιτρέπεται μόνο ακαίρεος αριθμός")

    # έλεγχος αν η ημερομηνία γέννησης είναι date
    if not isinstance(birth_date, date):
        raise ValueError("Η ημερομηνία γέννησης πρέπει να είναι πραγματική ημερομηνία")

    # έλεγχος αν η ημερομηνία υποβολής (εφόσον δόθηκε), είναι date
    if submission_date is not None and not isinstance(submission_date, date):
        raise ValueError("Η ημερομηνία υποβολής πρέπει να είναι πραγματική ημερομηνία")
    
    # αν δεν δόθηκε ημερομηνία υποβολής, χρησιμοποιείται η σημερινή
    if submission_date is None:
        submission_date = date.today()

    # έλεγχος ότι η γεννηση δεν είναι μετά την ημ. υποβολής
    if birth_date > submission_date:
        raise ValueError("Δε γίνεται η ημ. γεννησης να είναι μεταγενέστερη της ημ. αίτησης")

    age_months = (submission_date.year - birth_date.year) * 12 + (submission_date.month - birth_date.month) # ηλικία σε μήνες

    if submission_date.day < birth_date.day: # υπολογισμός ημέρας -> αν η ημ αίτησης είναι μικρότερη από την ημ γεννησης, (δηλ δεν εχει προλάβει να συμπληρωθεί ολοκληρος ο μήνας) τότε αφαίρεσε έναν μήνα από το σύνολο των μηνών age_months
        age_months = age_months -1

        # τα όρια των ηλικιών
    if age_months < MIN_AGE_MONTHS:
        return 0.0
    elif age_months < MAX_AGE_FULL_BENEFITS:
        return 1.0
    elif age_months < MAX_AGE_HALF_BENEFITS:
        if is_student or MIN_DISABILITY_PERCENT <= disability_percent:
            return 0.5
        return 0.0
    return 0.0


# UC-10
def large_family_increase(eligible_children):
    """ 
    Επιστρέφει πόσο αυξάνεται κάθε εισοδηματικό όριο για πολύτεκνες οικογένειες.

    Το ποσό του επιδόματος δεν αλλάζει. Αυξάνονται μόνο τα όρια εισοδήματος.

    - η τιμή "eligible_children" είναι το πλήθος των παιδιών που δικαιούνται το επίδομα.
    [δέχεται     -> ακέραιο αριθμό από 1 και πάνω]
    [δεν δέχεται -> αρνητικό, 0,  δεκαδικό αριθμό, str] -> βγάζει σφάλμα ValueError

    | 1 ή 2 παιδιά          -> 0.0 (καμία αύξηση)
    | 3 παιδιά και πάνω      -> 3.000€ για κάθε παιδί μετά το 2ο, δηλαδή 3.000 × (eligible_children − 2)

    [επιστρέφει  -> float με 2 δεκαδικά]
    """
    # ελεγχος εισόδου - μη ακεραιος αριθμός
    if not isinstance(eligible_children, int):
        raise ValueError("Ο αριθμός των παιδιών θα πρέπει να είναι ακέραιος αριθμός")
    
    # ελεγχος εισόδου - αρνητικός αριθμός
    elif eligible_children <= 0:
        raise ValueError("Ο αριθμός των παιδιών θα πρέπει να είναι θετικός")
    
    if eligible_children < 3:
        return float(0)
    else:
        return LARGE_FAMILY_INCREASE_PER_CHILD * (eligible_children - 2)
    
    

# UC-09
def income_factor(family_type, annual_income, limit_increase):
    """ 
    επιστρέφει το ποσοστό του επιδόματος που δικαιούται η οικογένεια με βάση το εισόδημά της. 

    - η τιμή "family_type" είναι ο τύπος οικογένειας.
    [δέχεται     -> "single" (μονογονεϊκή) ή "two_parents" (δύο γονείς)]
    [δεν δέχεται -> οτιδήποτε άλλο] -> βγάζει σφάλμα ValueError

    - η τιμή "annual_income" είναι το ετήσιο οικογενειακό εισόδημα.
    [δέχεται     -> δεκαδικό αριθμό από 0.0 (περιλαμβάνεται) και πάνω]
    [δεν δέχεται -> αρνητικό, ακεραιο,  str] -> βγάζει σφάλμα ValueError

    - η τιμή "limit_increase" είναι το σύνολο των αυξήσεων ορίων λόγω πολυτεκνίας ή/και αναπηρία γονέα.
    [δέχεται     -> ακέραιο ή δεκαδικό αριθμό από 0 και πάνω]
    [δεν δέχεται -> αρνητικό, str] -> βγάζει σφάλμα ValueError

    Τα αρχικά όρια (είναι ανοιχτά από πάνω)
     ποσοστό  | μονογονεϊκή             | δύο γονείς
    | 1.0    -> κάτω από 17.000€       -> κάτω από 25.000 €
    | 0.8    -> κάτω από 20.000€       -> κάτω από 30.000 €
    | 0.5    -> κάτω από 22.000€       -> κάτω από 33.000 €
    | 0.0    -> 22.000€ και πάνω       ->  33.000 € και πάνω 
    
    Όλα τα όρια αυξάνονται κατά limit_increase (π.χ. με αύξηση 3.000€, το 17.000 γίνεται 20.000). Η αύξηση υπολογίζεται από τις large_family_increase και parent_disability_increase. 
    Αν δεν ισχύει καμία, το limit_increase είναι 0 και τα όρια μένουν ίδια. 

    [επιστρέφει  -> float: 1.0, 0.8, 0.5 ή 0.0]
    """
    # έλεγχος αν ο τύπος οικογένειες ειναι str, συγκεκριμένα οι 2 παρακάτω τιμες
    if family_type not in ("single", "two_parents"):
        raise ValueError("Δεν περιέχει τις αναμενόμενες τιμές: 'single', 'two_parents'")
    
    # έλεγχος αν το οικ. εισόδημα ειναι θετικός ακεραιος αριθμός
    if not isinstance(annual_income, (float)) or  annual_income < 0:
        raise ValueError("Δεν είναι θετικός αριθμός")
    
    if not isinstance(limit_increase,  (int,float)) or  limit_increase < 0:
        raise ValueError("Δεν είναι θετικός αριθμός")
    
    # όρια ανάλογα με τον τύπο οικογένειας, αυξημένα κατά limit_increase - μονογονεική
    if family_type == "single":
        limit_full = SINGLE_LIMIT_FULL + limit_increase
        limit_08   = SINGLE_LIMIT_08  + limit_increase
        limit_05   = SINGLE_LIMIT_05  + limit_increase
    else:            # όρια ανάλογα με τον τύπο οικογένειας, αυξημένα κατά limit_increase - 2 γονείς
        limit_full = TWO_PARENTS_LIMIT_FULL  + limit_increase
        limit_08 = TWO_PARENTS_LIMIT_08      + limit_increase
        limit_05 = TWO_PARENTS_LIMIT_05      + limit_increase

    # έλεγχος του εισοδήματος, ωστε να δηλώθεί το ανάλογο ποσοστό που δικαιούται από το επίδομα 
    if annual_income < limit_full:
        return 1.0
    elif annual_income < limit_08:
        return 0.8
    elif annual_income < limit_05:
        return 0.5
    return 0.0



# UC-12
def apply_medical_exception(factor, medical_exception):
    """ 
    Eπιστρέφει το τελικό ποσοστό εισοδήματος, μετά την εξαίρεση για λόγους αναπηριας. # ενεργοποιείται μόνο όταν η income factor 0.0 και true medical_exception -> τοτε  αντι για 0.0 επιστρέφει 0.5

    Οικογένειες με παιδί που έχει αναπηρία από 67% και πάνω δεν απορρίπτονται λόγω εισοδήματος. Παίρνουν τουλάχιστον το μισό επίδομα.

    - η τιμή "factor" είναι το αποτέλεσμα της income_factor.
    [δέχεται     -> 1.0, 0.8, 0.5 ή 0.0]
    [δεν δέχεται -> οτιδήποτε άλλο] -> βγάζει σφάλμα ValueError

    - η τιμή "medical_exception" είναι True αν έστω και ένα παιδί που δικαιούται έχει αναπηρία από 67% και πάνω, αλλιώς False.
    [δέχεται     -> True ή False]
    [δεν δέχεται -> οτιδήποτε άλλο] -> βγάζει σφάλμα ValueError

    | factor 0.0 και medical_exception True  -> 0.5
    | σε κάθε άλλη περίπτωση                 -> το factor μένει ίδιο

    Η εξαίρεση δεν μειώνει ποτέ το ποσοστό.

    [επιστρέφει  -> float: 1.0, 0.8, 0.5 ή 0.0]
    """

    #έλεγχος αν ο συντελεστής εισοδήματος εχει τις αναμενομενες τιμές
    if factor not in VALID_INCOME_FACTORS:
        raise ValueError("Ο συντελεστής εισοδήματος πρέπει να είναι 1.0, 0.8, 0.5 ή 0.0")
     
     # Έλεγχος αν ειναι boolean
    if not isinstance(medical_exception, bool):
        raise ValueError("Επιτρέπεται μόνο 'True' - 'False'")
    
    # έλεγχος αν εχει αναπηρία και δεν πληρεί εισοδηματικά κρητήρια 
    if factor == 0.0 and medical_exception:
        return 0.5
    else:
        return factor



def passes_income_check(final_factor):
    """Επιστρέφει αν η αίτηση περνάει το εισοδηματικό κριτήριο και συνεχίζει.

    Αν δεν περνάει, η αίτηση απορρίπτεται με λόγο υπέρβαση εισοδηματικού ορίου και δεν υπολογίζεται ποσό.

    - η τιμή "final_factor" είναι το αποτέλεσμα της apply_medical_exception.
    [δέχεται     -> 1.0, 0.8, 0.5 ή 0.0]
    [δεν δέχεται -> οτιδήποτε άλλο] -> βγάζει σφάλμα ValueError

    | final_factor μεγαλύτερο από 0  -> True (η αίτηση συνεχίζει)
    | final_factor ίσο με 0          -> False (η αίτηση απορρίπτεται)

    [επιστρέφει  -> True ή False]
    """

    #έλεγχος αν ο συντελεστής εισοδήματος εχει τις αναμενομενες τιμές
    if final_factor not in VALID_INCOME_FACTORS:
        raise ValueError("Ο συντελεστής εισοδήματος πρέπει να είναι 1.0, 0.8, 0.5 ή 0.0")
    
    # ελεγχος - αν ειναι μεγαλυτερο από 0 η αίτηση συνεχίζει
    if final_factor > 0.0:
        return True
    else:
        return False





