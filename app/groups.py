def applications_per_status(applications):
    """Return a dict {status: number of applications}. {} if the list is empty."""
    # Ομαδοποίηση αιτήσεων --> μετράμε πόσες αιτήσεις έχει κάθε status
    counts = {}                                  
    for application in applications:            # περνάμε μία μία τις αιτήσεις
        key = application["status"]             # το status είναι το key
        counts[key] = counts.get(key, 0) + 1    # 0 αν δεν υπάρχει ακόμα, και +1
    return counts                                