

counter = 0
def fibonacci(n, multiplied=1):
	global counter
	print('\n->>n>',n,multiplied)
	if n > 0:
		print('n:> ',n,' multiplied before rebind',multiplied)
		multiplied *= n 
		print('n::>> ',n,'multipled::become after rebinding m * n ',multiplied)
		if n == 1:
			print('\t---n is one')
			return multiplied
		print('COUNTER IS: ', counter)
		fib(n -1, multiplied)
		print('\tCOUNTER IS: ', counter)
		counter += 1
		print('\tn:::>>> ',n,' :multiplied:> ',multiplied)
		print('\t::COUNTER IS: ', counter)

	

	
	



