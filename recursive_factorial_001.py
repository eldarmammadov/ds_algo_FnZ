

def fib(n, multiplied=1, list=[]):
	if n > 0:
		multiplied *= n
		list.append(multiplied) 
		fib(n -1, multiplied)
	return max(list)
	


	

	
	



