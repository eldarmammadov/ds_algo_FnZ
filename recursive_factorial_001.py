

def fib(n, multiplied=1, max_=[]):
	if n > 0:
		multiplied *= n
		max_.append(multiplied) 
		fib(n -1, multiplied)
	#max_ = maximum(list) #no need just the last one in call stack is the biggest
	return max_[-1]
	
	
	
def maximum(list):
	for a in range(len(list)-1):
		if a == len(list):
			break
		if list[a] > list[a+1]:
			prev = list[a]
			next = list[a+1]
			list[a] = next
			list[a+1] = prev
	return list[-1]
			
			
			
def f(n):
"""the very best way to write factorial found a day later, <<return f(n-1) * n >> was taken by me from another resource,...f = factorial(n-1) \n return f * n"""
	if n == 1:
		return 1
	return f(n-1)*n
	


	

	
	



