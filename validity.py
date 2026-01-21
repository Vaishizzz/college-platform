from datetime import datetime

def get_status(role, admission_year=None):
    if role in ["BE","ME","PhD"]:
        if not admission_year:
            return "student"
        durations = {"BE":4,"ME":2,"PhD":5}
        current_year = datetime.now().year
        if current_year >= admission_year + durations[role]:
            return "alumni"
        else:
            return "student"
    else:
        return role  # Faculty or Admin
