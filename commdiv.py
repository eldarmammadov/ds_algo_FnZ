counter = 0
def gcdIter2(a,b, counter=0):
	#global counter
	print('counter ', counter)
	print('a ', a, '\tb', b)
	while b:
		print('counter ', counter)
		print('a ', a, '\tb', b)
		a, b = b, a %b
		counter += 1
	return a
	
frame = 0
def gcdRecur(a,b):
"""added comments and prints and variable mechanism through this article https://understanding-recursion.readthedocs.io/en/latest/05%20Swapped.html"""
	global frame
	print('frame #: \t', frame)
	if a > b:
		c = a % b
		if c == 0:
			print('\tbase #: ', frame)
			return b
		frame += 1
		print('recurr frame #: \t', frame)
		r = gcdRecur(b, c)
		frame -= 1
		print('recurr frame #: \t', frame, '\tr>>',r)
		return r
	else:
		print('swapping paramteres in frame #: ', frame)
		return gcdRecur(b,a)
