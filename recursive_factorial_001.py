

def fib(n, multiplied=1, list=[]):
	if n > 0:
		multiplied *= n
		list.append(multiplied) 
		fib(n -1, multiplied)
	max_ = maximum(list)
	return max_
	
	
	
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
			
	


	

	
	



