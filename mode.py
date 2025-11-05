def mode(numbers):
    freq={}
    for num in numbers:
        freq[num]=freq.get(num,0)+1

    max=-1
    mode=None
    for num, count in freq.items():
        if count>max:
            max=count
            mode=num
    return mode
