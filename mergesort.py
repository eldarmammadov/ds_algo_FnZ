def ms(array, buffer=None):
	if buffer is None:
		buffer = []
	length = len(array)
	middle = length // 2
	print('\tarray\t',array)
	if length == 1:
		print('array[0]>>>',array[0])
		print('buffer\t', buffer)
		return ms_merge(array[0], buffer)
	else:
		ms(array[:middle])
		ms(array[middle:])
	print('finish')
	
	
def ms_merge(value,array=None):
	if array is None:
		array =[]
	print('entered :: buffer list::', array, 'merging:: value::',value)
	if array:
		for i in range(len(array)):
			print('\t\ti',i,'\t','array\t',array)
			if array[i] < value:
				array.append(0)
				array[i+1].append(value)
				print('if:\t',array[i],array[i+1])
			else:
				array.append(0)
				print(array[i],array[i+1])
				array[i],array[i+1]=value,array[i]
				print('else:\t',array[i],array[i+1])
	else:
		array.append(value)
	print('\n::merged::\t',array)
	return array
