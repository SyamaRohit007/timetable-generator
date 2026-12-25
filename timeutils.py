def to_minutes(text):
    parts = text.split(":")
    hours = int(parts[0])
    minutes = int(parts[1])
    hours_to_mins = hours*60
    total_mins = hours_to_mins+minutes
    return total_mins 

print(to_minutes("08:50"))
print(to_minutes("00:00"))
print(to_minutes("22:45"))
print(to_minutes("06:00"))