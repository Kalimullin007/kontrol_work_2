class Gain:
	def __init__(self, level):
		if level < -12 or level > 12 or level % 2 != 0:
			raise ValueError('Допустимы только четные число от -12 до 12!')
		self.level = level

	@property
	def level(self):
		return self._level

	@level.setter
	def level(self, new_level):
		if new_level < -12 or new_level > 12 or new_level % 2 != 0:
			raise ValueError('Допустимы толлько четные числа от -12 до 12!')
		self._level = new_level

	def turn(self, steps):
		if type(steps) != int:
			raise ValueError('Должно быть целым числом!')
		self.level = self.level + steps * 2

gain = Gain(-8)
gain.turn(3)
assert gain.level == -2
gain.level = 10
gain.turn(1)
assert gain.level == 12









	
