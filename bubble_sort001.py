

def bubble(arr,sorted=[]):
	sorted = [None] * (len(arr))
	unsorted = True
	counter = 0
	length = len(arr)
	while unsorted:
		unsorted = False
		counter += 1
		print('counter ->' ,counter)
		if counter == length:
			break
		for k in range(len(arr)):
			print(k)
			try:
				
				if arr[k] >= arr[k+1]:
					
					sorted[k] = arr[k]
					sorted[k+1] = arr[k+1]
					arr[k] = sorted[k+1]
					arr[k+1] = sorted[k]
					print(arr)
			except:
				print('error::\n::')
				unsorted = True
	return arr
	
	
def bs(n):
	length = len(n)
	while length >= 0:
		for i in range(length - 1):
			if n[i] > n[i+1]:
				next = n[i+1]
				prev = n[i]
				#n[i], n[i+1] = n[i+1], n[i]
				n[i] = next #in-place mutation
				n[i+1] = prev
		length -= 1
	return n
	


list = [4,3,2,1, 7,9,8,12,60]
s = list[:]
bubble(list)


