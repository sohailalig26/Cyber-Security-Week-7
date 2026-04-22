def hash_function(key):
    total = 0
    
    for ch in key:
        total = total + ord(ch)   # ASCII value add karo
    
    return total

print(hash_function("apple"))
print(hash_function("banana"))