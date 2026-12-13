

def insertion_sort(a=[]):
"""taken from a book named Algoritm Design written in 80s'"""
	n = len(a)
	for i in range(n):
		j = i
		while j>0 and a[j] < a[j-1]:
			a[j],a[j-1]=a[j-1],a[j]
			j -= 1
	return a
	


