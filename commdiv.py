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
	

