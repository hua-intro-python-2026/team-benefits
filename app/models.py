"""Κλάση Application.

Κάθε Application είναι μία αίτηση για το επίδομα παιδιού. Για κάθε αίτηση κρατάμε τα παρακάτω 4 στοιχεία με κάθε εγγραφή:
    applicant:          το όνομα του αιτούντα
    number_of_children: πλήθος παιδιών ανά αίτηση
    annual_income:      το ετήσιο οικογενειακό εισόδημα
    status:             σε ποια κατάσταση είναι η αίτηση

Επιτρέπεται:
    - Το όνομα του αιτούντα πρέπει να είναι str με τουλάχιστον ένα χαρακτήρα
    - Το πλήθος των παιδιών πρέπει να είναι ακέραιος από 0 και πάνω
    - Το ετήσιο οικογενειακό εισόδημα είναι 0 ή μεγαλύτερο είτε ακέραιος είτε δεκαδικός.
    - Η κατάσταση της αίτησης μπορεί να είναι μόνο "approved", "pending" ή "rejected"
Αλλιώς η αίτηση δεν δημιουργείται και βγαίνει ValueError.

Μέθοδοι:
    - monthly_amount(): υπολογίζει το μηνιαίο ποσό της αίτησης. Υπολογίζει το άθροισμα από το ποσό κάθε παιδιού
    από την base_amount. Αν η αίτηση είναι pending ή rejected, επιστρέφει 0.0.
    - to_dict(): τη μετατρέπει σε λεξικό, για να την αποθηκεύσει η save_records.
"""

from app.costs import base_amount
from app.rules import APPROVED, PENDING, REJECTED

VALID_STATUSES = (APPROVED, PENDING, REJECTED)  # οι επιτρεπόμενες καταστάσεις μιας αίτησης


class Application:
    """Μία αίτηση για το επίδομα παιδιού."""

    def __init__(self, applicant, number_of_children, annual_income, status):
        """Ελέγχει τις τιμές και δημιουργεί την αίτηση. Αν κάποια τιμή δεν επιτρέπεται, βγάζει ValueError."""
        if not isinstance(applicant, str) or applicant == "":
            raise ValueError("Το όνομα του αιτούντα πρέπει να είναι κείμενο με τουλάχιστον έναν χαρακτήρα")

        # το bool ελέγχεται ξεχωριστά, γιατί στην Python το True μετράει και ως int
        if not isinstance(number_of_children, int) or isinstance(number_of_children, bool):
            raise ValueError("Το πλήθος των παιδιών πρέπει να είναι ακέραιος αριθμός")
        if number_of_children < 0:
            raise ValueError("Το πλήθος των παιδιών δεν μπορεί να είναι αρνητικό")

        if not isinstance(annual_income, (int, float)) or isinstance(annual_income, bool):
            raise ValueError("Το ετήσιο εισόδημα πρέπει να είναι αριθμός")
        if not annual_income >= 0:  # με το not απορρίπτεται και το nan
            raise ValueError("Το ετήσιο εισόδημα πρέπει να είναι 0 ή μεγαλύτερο")

        if status not in VALID_STATUSES:
            raise ValueError("Η κατάσταση πρέπει να είναι approved, pending ή rejected")

        self.applicant = applicant
        self.number_of_children = number_of_children
        self.annual_income = annual_income
        self.status = status

    def __repr__(self):  
        """Επιστρέφει την αίτηση ως κείμενο, για να διαβάζεται εύκολα."""  
        return (  
            f"Application({self.applicant!r}, {self.number_of_children}, "  
            f"{self.annual_income}, {self.status!r})"  
        )
    
    def monthly_amount(self):
        """Επιστρέφει το μηνιαίο ποσό της αίτησης (float). Αν δεν είναι approved, επιστρέφει 0.0."""
        if self.status != APPROVED:
            return 0.0

        total = 0.0
        for child_order in range(1, self.number_of_children + 1):  # 1ο παιδί, 2ο παιδί, ...
            total = total + base_amount(child_order)
        return total

    def to_dict(self):
        """Επιστρέφει την αίτηση ως λεξικό, με τα ονόματα των στηλών του CSV."""
        return {
            "applicant": self.applicant,
            "number_of_children": self.number_of_children,
            "annual_income": self.annual_income,
            "status": self.status,
        }
