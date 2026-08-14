from datetime import datetime, timedelta
current_time = datetime.now()
one_day=timedelta(days=1)
print("Current date and time:", current_time)
print("One day from now:", current_time + one_day)