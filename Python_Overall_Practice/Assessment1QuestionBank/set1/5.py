"""5. Write a function that accepts any number of arguments and returns a dictionary
showing the frequency of each value"""
def frequency(*args):
    freq={}
    for i in args:
        if i not in freq:
            freq[i]=1
        else:
            freq[i]+=1
    return freq
print(frequency(12,34,12,1,2,3,2,1,3,5,7,877,65,423,123))