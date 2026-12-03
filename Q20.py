# Q20: Demonstrate string formatting using the format() method and f-strings.

name = "Aarav"
subject = "Python"
score = 94.5

msg_format_1 = "Student {} scored {:.1f} in {}.".format(name, score, subject)
msg_format_2 = "Name: {n}, Subject: {s}, Score: {m:.2f}".format(
    n=name, s=subject, m=score
)

msg_fstring = f"Student {name} scored {score:.1f} in {subject}."

print("Using format() (positional):", msg_format_1)
print("Using format() (named):     ", msg_format_2)
print("Using f-string:             ", msg_fstring)

