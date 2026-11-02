def get_permutations(s):
    
    if len(s) <= 1:
        return [s]
    
    perms = []
    for i, char in enumerate(s):
        remaining = s[:i] + s[i+1:]
        for sub_perm in get_permutations(remaining):
            perms.append(char + sub_perm)
            
    return perms

print(get_permutations("xyz"))

