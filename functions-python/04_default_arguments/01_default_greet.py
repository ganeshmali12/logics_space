# Default arguments - a fallback value used when the caller
# doesn't provide one

def greet(name="Student"):
    print("Hello,", name, "!")


greet()             # no argument given -> uses the default "Student"
greet("Priya")      # argument given -> overrides the default
