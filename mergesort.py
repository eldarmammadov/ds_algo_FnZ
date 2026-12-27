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
		return result
	else:
		ms(array[:middle], buffer)
		ms(array[middle:], buffer)
	print('finish')
	
	
def ms_merge(value,array):
	print('entered :: buffer list::', array, 'merging:: value::',value)
	if array:
		for i in range(len(array)):
			print('\t\ti',i,'\t','array\t',array, value)
			if array[-1-i] < value:
				buff = array[:i]
				buffh=array[i:]
				array.append(value)
				array.extend(buff)
				array.extend(buffh)
				break
		else:
			buff2 = array[:]
			array[0]=value
			array.extend(buff2)
	else:
		array.append(value)
	print('\n::merged::\t',(array))
	return array
