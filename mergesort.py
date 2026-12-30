buffer = []
c = 0

def ms(array):
	global buffer, c
	length = len(array)
	middle = length // 2
	print('\tarray\t',array)
	if length == 1:
		print('array[0]>>>',array[0])
		print('buffer\t', buffer)
		result= ms_merge(array[0], buffer)
		print('\tresult', result)
		return result
	else:
		left = ms(array[:middle])
		right = ms(array[middle:])
	print('<<<finished ', left)
	print('counter::', c)
	print('finished>>>', right)
	print('counter<:>', c)
	c += 1
	print('::buffer::', buffer)
	return buffer
	
def ms_merge(value,array):
	print('entered :: buffer list::', array, 'merging:: value::',value, '\tlen',len(array))
	length=len(array)
	buff =''
	buff0 = ''
	buff2=''
	if array:
		for i in range(length):
			print('\t\ti',i,'\t','array\t',array, value)
			if array[-1-i] < value:
				if i == 0:
					array.append(value)
					return array
					break
				before_i = array[:length-i]
				after_i_ext=array[length-i:]
				print('\t0\tbuff\t',before_i,'\tbuff0\t',after_i_ext,'\tarray',array)
				array=before_i
				print('\t1\tbuff\t',before_i,'\tbuff0\t',after_i_ext,'\tarray',array)
				array.append(value)
				print('\t2\tbuff\t',before_i,'\tbuff0\t',after_i_ext,'\tarray',array)
				array.extend(after_i_ext)
				print('\t3\tbuff\t',before_i,'\tbuff0\t',after_i_ext,'\tarray',array)
				return array
				break
		else:
			array.insert(0,value)
			print('else array\t',array)
			return array
	else:
		array.append(value)
	print('\n::merged::\t',(array))
	return array
	
	
a=[2,3,1,4,6,5]


if __name__ == '__main__':
	ms(a)

