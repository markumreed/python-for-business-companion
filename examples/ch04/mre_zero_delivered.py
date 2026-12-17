# A minimal reproducible example: the smallest program that fails in the same way.
def on_time_rate(on_time, delivered):
    return on_time / delivered


print(on_time_rate(0, 0))  # SUP06 Priority on March 30: no deliveries recorded yet
