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
	global frame
	print('frame #: ', frame)
	if a > b:
		c = a % b
		if c == 0:
			print('base #: ', frame)
			return b
		print('recurr frame #: ', frame)
		frame += 1
		return gcdRecur(b, c)
	else:
		print('swapping paramteres in frame #: ', frame)
		return gcdRecur(b,a)
