def ms(array, buffer=None):
	if buffer is None:
		buffer = []
	length = len(array)
	middle = length // 2
	print('\tarray\t',array)
	if length == 1:
		print('array[0]>>>',array[0])
		print('buffer\t', buffer)
		result= ms_merge(array[0], buffer)
		return tuple(result)
	else:
		ms(array[:middle], buffer)
		ms(array[middle:], buffer)
	print('finish')
	
	
def ms_merge(value,array):
	print('entered :: buffer list::', array, 'merging:: value::',value)
	if array:
		for i in range(len(array)):
			print('\t\ti',i,'\t','array\t',array, value)
			if array[i] < value:
				print('IF\n')
				array.append(0)
				array.append(value)
				print('if:\t',array[i],array[i+1])
			else:
				print('ELSE')
				array.append(0)
				print(array[i],array[i+1])
				array[i],array[i+1]=value,array[i]
				print('else:\t',array[i],array[i+1])
	else:
		array.append(value)
	print('\n::merged::\t',set(array))
	return tuple(array)
