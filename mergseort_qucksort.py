def quicksort(arr, low, high):
	if high <= low:
		return
	j = partition(arr, low, high)
	quicksort(arr, low, j - 1)
	quicksort(arr, j+1, high)
	
	
def partition(arr, low, high):
	i = low
	j = high + 1
	while True:
		
		
def mergesort(array, low, high):
	if low < high:
		print('array\t',array,'low\t', low,'high\t', high)
		middle = (low+high)//2
		print('middle\t',middle)
		mergesort(array, low, middle)
		print([0]*12)
		mergesort(array, middle+1, high)
		merge(array,low, middle,high)


def merge(s,low,middle,high):
	print(s,'\t',high,'\t',low)
	buffer1=[]
	buffer2=[]
	for i in range(low):
		print('i\t',i)
		if i <= middle:
			print(buffer1)
			buffer1.append(s[i])
		i += 1
	for i in range(middle+1, high):
		print('middle +', middle)
		if i <= high:
			buffer2.append(s[i])
		i += 1
	i = low
	while buffer1 or buffer2:
		if buffer1[i] <= buffer2[i]:
			s[i] = buffer1[i]
		else:
			s[i] = buffer2[i]
		i += 1
	while buffer1:
		s[i] = buffer1[i]
		i += 1
	while buffer2:
		s[i] = buffer2[i]
		i += 1
		
