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
		print('\nmergesort\n')
		print('array\t',array,'low\t', low,'high\t', high)
		middle = (low+high)//2
		print('middle\t',middle)
		mergesort(array, low, middle)
		print(array,low,middle)
		mergesort(array, middle+1, high)
		print(array, middle+1, high)
		merge(array,low, middle,high)
		print('merge\t',array,low, middle,high)


def merge(s,low,middle,high):
	print(s,'high\t',high,'low\t',low)
	buffer1=[]
	buffer2=[]
	for i in range(low):
		print('i\t',i)
		if i <= middle:
			print('buffer1:',buffer1)
			buffer1.append(s[i])
		i += 1
	for i in range(middle+1, high):
		print('middle +', middle)
		print('\ti\t', i)
		if i <= high:
			buffer2.append(s[i])
		i += 1
	i = low
	print(i)
	print(low)
	while buffer1 or buffer2:
		print('real sorting operation taking in place\n::')
		print('buffer1\t', buffer1[i])
		print('buffer2\t', buffer2[i])
		if buffer1[i] <= buffer2[i]:
			s[i] = buffer1[i]
		else:
			s[i] = buffer2[i]
		print('s[i]\t',s[i])
		i += 1
	print('dequeue part::some recurs arr[i:] maybe needed')
	while buffer1:
		s[i] = buffer1[i]
		i += 1
	while buffer2:
		s[i] = buffer2[i]
		i += 1
		
