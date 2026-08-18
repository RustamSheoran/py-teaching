def find_occurrences(s1, s2):
    indices = []
    start = 0
    while True:
        idx = s1.find(s2, start)
        if idx == -1:
            break
        indices.append(idx)
        start = idx + 1
        
    if len(indices) == 0:
        return -1
    return indices

print(find_occurrences("abracadabra", "a"))
