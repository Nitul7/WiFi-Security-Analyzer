def check_security(signal):

    if signal > -50:
        return "Strong Signal"

    elif signal > -70:
        return "Medium Signal"

    else:
        return "Weak Signal"