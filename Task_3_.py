class Track:
	def __init__(self, track_id, minutes):
		if type(minutes) != int or minutes < 0 or minutes > 59:
			raise ValueError('Длительность записи должно быть целым положительным числом в минутах!')
		self.track_id = track_id
		self.minutes = minutes


class PlayList:
	def __init__(self, limit):
		if type(limit) != int or limit < 0 or limit > 59:
			raise ValueError('Лимит должен быть целым положительным числом в минутах!')
		self._limit = limit
		self.playlist = []

	@property
	def limit(self):
		return self._limit


	def total_minutes(self):
		return sum(a.minutes for a in self.playlist)

	@property
	def free_time(self):
		return self.limit - self.total_minutes()

	def add(self, track):
		for tr in self.playlist:
			if tr.track_id == track.track_id:
				raise ValueError('такой track_id уже имеется')

		if self.total_minutes() + track.minutes > self.limit:
			raise ValueError('Превышен лимит!')

		self.playlist.append(track)

	def play_next(self):
		if len(self.playlist) == 0:
			return None
		else:
			return self.playlist.pop(0)
			

class Radio:
	def __init__(self, limit):
		if type(limit) != int or limit < 0 or limit > 59:
			raise ValueError('Лимит должен быть целым положительным числом в минутах!')
		self.playlist = PlayList(limit)


	@property
	def limit(self):
		return self._limit

	def shedule(self, track):
		self.playlist.add(track)

	def broadcast(self):
		self.playlist.play_next()

	@property
	def free_time(self):
		return self.playlist.free_time

radio = Radio(8)
song = Track('A', 3)
radio.shedule(song)
radio.shedule(Track('B', 5))
assert radio.playlist.free_time == 0
assert radio.broadcast() is song
assert radio.playlist.free_time == 3







