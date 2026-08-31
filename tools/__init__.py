from .arithmetic import *
from .date_time import *

from schemas import TwoNumbers

TOOLS = {
    "add": {
		"function": add,
		"arg_schema": TwoNumbers
	},
    "subtract": {
		"function": subtract,
		"arg_schema": TwoNumbers
	},
    "multiply": {
		"function": multiply,
		"arg_schema": TwoNumbers
	},
    "divide": {
		"function": divide,
		"arg_schema": TwoNumbers
	},
    "getDate": {
		"function": getDate,
		"arg_schema": None
	},
    "getTime": {
		"function": getTime,
		"arg_schema": None
	}
}