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
		
frame=0	
def itos(number, divisor,letters=[]):
	if divisor == 1:
		return letters
	if number // 1000 != 0:
		letters.append(number//divisor)
	elif number // 100 != 0:
		letters.append(number//divisor)
	elif number // 10 != 0:
		letters.append(number//divisor)
	r = itos(number % divisor, divisor/10, letters)
	print(letters)
	
	
def rec(a, res=[]):
	if a // 1000 != 0:
		res.append(a//1000)
		r = rec(a%1000)
		return res
	elif a // 100 != 0:
		res.append(a//100)
		r = rec(a%100)
		return res
	elif a // 10 != 0:
		res.append(a//10)
		r = rec(a%10)
		return res
	elif a // 1 !=0:
		res.append(a//1)
	return res
		
	
#recrsively get int to str
#with %
count = 0
def modConb(a,res=None):
	if res is None:
		res = []
	global count
	print('count\t', count,'\n')
	print('a\t',a)
	print('res\t',res)
	if a // 10 == 0:
		print('here')
		res.append(a)
		return res
	r= a % 10
	print('a\t',a)
	print('res\t',res)
	print('r\t\t',r)
	res.append(r)
	count += 1
	return modConb(a // 10,res)
	
a = [chr(r) for r in modConb(1230)]	
b = [ord(rr) for rr in a]
	
	
	
	
	
	
	
