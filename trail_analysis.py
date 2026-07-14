def filter_high_efficacy(patients):
    return [p for p in patients if p['efficacy_score'] > 0.75]