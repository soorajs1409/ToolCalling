from datetime import datetime

def getDate():
	"""Returns the current date"""
	return datetime.now().strftime("%d-%m-%Y")

def getTime():
	"""Returns the current time"""
	return datetime.now().strftime("%H:%M:%S")