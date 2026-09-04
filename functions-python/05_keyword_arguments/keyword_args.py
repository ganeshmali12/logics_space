# Keyword arguments - passing values by parameter NAME
# so the order you write them in no longer matters

def student_info(name, age, course):
    print(name, "is", age, "years old and studies", course)


# Positional - order matters here
student_info("Kabir", 19, "IMCA")

# Keyword - order does NOT matter
student_info(course="IMCA", name="Kabir", age=19)
