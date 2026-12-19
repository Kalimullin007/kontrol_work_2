class Answer:
	def __init__(self, points):
		if type(points) != int or points <= 0:
			raise ValueError('Должно быть целым числом больше 0')
		self.points = points
		self.all_answers = []

	def score(self):
		return self.points

class FastAnswer(Answer):
	def __init__(self, points, bonus):
		if bonus < 0:
			raise ValueError('Должно быть положительным числом!')
		self.bonus = bonus
		super().__init__(points)

	def score(self):
		return self.points + self.bonus


class HintAnswer(Answer):
	def __init__(self, points, penalty):
		if penalty < 0:
		    raise('Должно быть положительным числом!') 
		self.penalty = penalty
		super().__init__(points)

	def score(self):
		if self.penalty > self.points:
			return 0
		else:
			return self.points - self.penalty


class Scoreboard:
	def __init__(self):
		self.all_answers = []

	def add(self, answer):
		self.all_answers.append(answer)

	def total(self):
		all_points = 0
		for answer in self.all_answers:
			all_points += answer.score()
		return all_points

board = Scoreboard()
board.add(FastAnswer(5, 2))
board.add(HintAnswer(3, 5))
assert board.total() == 7






