
def applications_with_status(applications, status):
    """Return a new list with the applications that have this status, in the same order. [] if none."""
    # Φίλτρο: κρατάμε μόνο τις αιτήσεις με το ζητούμενο status
    result = []                          # νέα κενή λίστα για το αποτέλεσμα
    for application in applications:     # περνάμε μία μία τις αιτήσεις με τη σειρά
        if application["status"] == status:   # ταιριάζει το status;
            result.append(application)        # αν ναι τότε την προσθέτουμε
    return result