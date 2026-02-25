def reverse_string(s):
    # Base Case
    if len(s) <= 1:
        return s
    
    # Recursive Case
    return reverse_string(s[1:]) + s[0]


# Example usage
print(reverse_string("hello"))
