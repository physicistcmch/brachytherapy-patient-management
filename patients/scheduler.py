from datetime import date, timedelta
from .models import TreatmentSchedule


AVAILABLE_DAYS = [6, 0, 1, 2]
MAX_PATIENTS_PER_DAY = 5


def is_available_day(d):
    return d.weekday() in AVAILABLE_DAYS


def booked_count(d):
    return TreatmentSchedule.objects.filter(treatment_date=d).count()


def is_date_full(d):
    return booked_count(d) >= MAX_PATIENTS_PER_DAY


def get_next_available_date(start_date):
    current = start_date

    while True:
        if is_available_day(current) and not is_date_full(current):
            return current
        current += timedelta(days=1)


def generate_treatment_dates(treatment_type, start_date=None):
    number_of_dates = 3 if treatment_type == 'Applicator' else 2

    if start_date is None:
        start_date = date.today()

    dates = []
    first_date = get_next_available_date(start_date)
    dates.append(first_date)

    while len(dates) < number_of_dates:
        next_date = dates[-1] + timedelta(days=7)

        while not is_available_day(next_date) or is_date_full(next_date):
            next_date += timedelta(days=1)

        dates.append(next_date)

    return dates