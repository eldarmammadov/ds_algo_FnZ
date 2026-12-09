def mValue(n,max=None):
""" I wrote some recursive f(), main nuisance in recursive f()
	is that main frame should call recurive, and return value,
	otherwise value reached at the top stack (LastoneofIFO) vanishes
	between recursively returning backs."""
    if not max:
        max = n[0]
    #base case
    if len(n) < 2:
        return max
    else:
        if max > n[1]:
            mValue(n[1:],max)
        else:
            max = n[1]
    return mValue(n[1:],max)
            
            
mValue([3,33,4,55])
		
		

