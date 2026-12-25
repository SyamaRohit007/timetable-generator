def to_minutes(text):
    parts = text.split(":")
    hours = int(parts[0])
    minutes = int(parts[1])
    hours_to_mins = hours*60
    total_mins = hours_to_mins+minutes
    return total_mins 


def to_time_text(total_minutes):
    hours = total_minutes // 60
    mins = total_minutes % 60 
    return f"{hours:02d}:{mins:02d}"


print(to_minutes("08:50"))
print(to_minutes("00:00"))
print(to_minutes("22:45"))
print(to_minutes("06:00"))

print(to_time_text(530)) 
print(to_time_text(1365))