buffer = []
c = 0

def ms(array):
	global buffer, c
	length = len(array)
	middle = length // 2
	if length == 1:
		result = ms_merge(array[0], buffer)
		return result
	else:
		left = ms(array[:middle])
		right = ms(array[middle:])
	c += 1
	return buffer
	
def ms_merge(value,array):
	length=len(array)
	if array:
		for i in range(length):
			if array[-1-i] < value:
				if i == 0:
					array.append(value)
					return array
					break
				before_i = array[:length-i]
				after_i_ext=array[length-i:]
				array=before_i
				array.append(value)
				array.extend(after_i_ext)
				return array
				break
		else:
			array.insert(0,value)
			return array
	else:
		array.append(value)
	return array
	
	
a=[2,3,1,4,6,5]


if __name__ == '__main__':
	ms(a)

