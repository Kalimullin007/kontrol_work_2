class Host:
	def __init__(self, host_id):
		self.host_id = host_id

class Show:
    def __init__(self, show_id):
        self.show_id = show_id

class Studio:
	def __init__(self):
	    self.hosts = []
	    self.shows = {}

	def add_host(self, host):
		for h in self.hosts:
			if h.host_id == host.host_id:
				raise ValueError('Идентефикаторы должны быть уникальными')

		self.hosts.append(host)

	def add_show(self, show):
		for sh in self.shows:
			if sh.show_id == show.show_id:
				raise ValueError('Идентефикаторы должны быть уникальными')
		self.shows[show] = []

	def join(self, host_id, show_id):
		found_show = None
		for sh in self.shows:
			if sh.show_id == show_id:
				found_show = sh
		if found_show == None:
			raise ValueError('Шоу с таким айди нет!')

        found_host = None
		for h in self.hosts:
		    if h.host_id == host_id:
		    	found_host = h
		if found_host == None:
			raise ValueError('Ведущего с таким айди нет!')

		if len(self.shows[found_show]) < 2:
			self.shows[found_show].append(found_host)

		else:
			raise ValueError('В этом шоу мест нет!')

	def leave(self, host_id, show_id):
		found_show = None
		for sh in self.shows:
			if sh.show_id == show_id
			    found_show == sh
        if found_show == None:
        	raise ValueError('Шоу с таким айди нет!')

        found_host = None
        for h in self.hosts:
        	if h.host_id == host_id:
        		found_host = h

        if found_host == None:
        	raise ValueError('Ведущего с таким айди нет!')

        if found_host in self.shows[found_show]:
        	self.shows[found_show].remove(found_host)

    def shows_for(self, host_id):
    	found_host = None
    	for h in self.hosts:
    		if h.host_id == host_id
    		    found_host = h
    	
    	res = []
    	for hosts in self.shows(values):
    		if found_host in hosts:
    			res.append(host)

    	return res 























