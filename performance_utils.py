def update_message(func):
    def wrapper(*args, **kwargs):
        print("\nUpdating Employee Performance...")
        return func(*args, **kwargs)
    return wrapper


# Normal helper functions

def total_tasks(df):
    """Return total completed tasks"""
    return df["Completed"].sum()


def average_rating(df):
    """Return average employee rating"""
    return df["Rating"].mean()


def achievement(completed, target):
    """Return achievement percentage"""
    if target > 0:
        return (completed / target) * 100
    else:
        return 0
