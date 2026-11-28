

counter = 0
def fibonacci(n, multiplied=1):
"""suspension of invocation of first calls then coming back in a nested sequence taht gives multipliers first value to return"""
	global counter
	print('counter\t',counter,'\n->>n>\t',n,multiplied)
	if n > 0:
		print('n:> \t',n,' multiplied before rebind\t',multiplied)
		multiplied *= n 
		print('n::>> \t',n,'multipled::become after rebinding m * n \t',multiplied)
		if n == 1:
			print('\t---n is one\t')
			return multiplied
		print('COUNTER IS: \t', counter)
		fib(n -1, multiplied)
		print('\tCOUNTER IS: \t', counter)
		counter += 1
		print('\tn:::>>> \t',n,' :multiplied:> \t',multiplied)
		print('\t::COUNTER IS: \t', counter)

	

	
	



