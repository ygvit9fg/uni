# I need to write a func that will change all values to one certain type, filter out reconds with ,issing or incorrect fields
# and calc avg time . Here I will use the same structure as on the platfrom, I divide operations on funcs
# I actually dont gei this task, its too complicate for me at first, so I will paste code from ai responce, try to understand it and then
# I will write my own code with the same logic but without any help tools:
from numbers import Number               # so this is just imports for data types to use them in annotations
from typing import Any, Dict, List, Union # annotations is just a text thta provides info about some idk what because I dont understand this

RawDataRecord = Dict[Any, Union[Number, str, None]]
FilteredDataRecord = Dict[Any, Union[Number, str]]

def _parse_number(value: Any) -> int | float | None: #so this is parsing function, which say can we return input as a number int or float, because due to description, we have to return only numbers
      if value is None or isinstance(value, bool):  # isinstance() checks does the object is boolean or not (as same as isdigit() but for boolean type)
         return None                                # usually isinstace works like that: isinstance(object, classinfo) , where object is what we check and classinfo is with what type or class we compare that object
     if isinstance(value, (int, float)): # here , if value is int of float, we return it because this is what we need, but if the value is str, for example,
         return value                    # we will add it to the cleaned variable through strip() by a comma
     if isinstance(value, str):
         cleaned = value.strip() # if value is not str,int or float, in means that its a trash or None, so we return None
         if not cleaned:
             return None
         try:                   # here the first type "try except" scheme is used, and here if our value is in cleaned (so it means its a str), we try to
             num = float(cleaned)  # change type of this value to float. then, if its possible, it means that we also can change type from float to int,
             return int(num) if num.is_integer() else num # then, we return our value as an int IF its an integer (float) , if not, we return num as str
         except ValueError: # but all thata "try" sutff works except of the ValueError, if there is ValuError we return None
             return None
     return None # in all other cases, we return none


def _is_valid_record(record: Any) -> bool: # this is funcion for checking is dict is appropriate for later checking proccesses or not. So first of all we check
     if not isinstance(record, dict): # is record is a dict or not, if not, we return False
         return False                 # also, if "timestamp" is None, we return False because its not appropriate variant for us
     if record.get("timestamp") is None:
         return False               # if metric is not a str or after strip metric is empty, we return False
     metric = record.get("metric")
     if not isinstance(metric, str) or not metric.strip():
         return False
     if _parse_number(record.get("value")) is None: # here we use _parse_numver function and then we take "value"`s value from record, if it equals to None,`
         return False                               # we return None, because it means that we dont get the number from the input in _parse_number func, so
     return True                                    # its definietly not int or float, and its not appropriate for us


def temp_filter(raw_data: List[RawDataRecord]) -> List[FilteredDataRecord]: # this function returns new list with only valid chars from raw data
     """Filter out records with missing or incorrect fields."""             # here for the records in raw data, then we use prev func, and if if record
     return [dict(record) for record in raw_data if _is_valid_record(record)]  # is not False or None, this record is appropriate and we add them into
                                                                            # a new record dict with the same keys

def temp_map(mapped_data: List[FilteredDataRecord]) -> List[FilteredDataRecord]: # this function is: takes list mapped_data after filtration,
     """Convert all values to specific type.""" # then it creates empty list named result for new dictionaries,
     result: List[FilteredDataRecord] = [] # then we go after each record from that mapped_data and do a new copy of dict record through "update"
     for record in mapped_data:
         updated: FilteredDataRecord = dict(record) # then we check keys and values, if there is field in key and value, and field is already in a new list for
         for field in ("key", "value"):  # a new appropriate data, we parse via _parse_number with parameters and add it into the "parsed" variable
             if field in updated:
                 parsed = _parse_number(updated[field])
                 if parsed is not None:      #if new parsed is not None, we add it to the key with field order and then use it in the next iteration
                     updated[field] = parsed
         result.append(updated)             # after everything is done, we add it into result (its a list for clear data)
     return result # then we return clear result

def temp_reduce(mapped_data: List[FilteredDataRecord], default: Number) -> Number: # this function calculate temperature amd average
     """Calculate the average temperature."""
     values: List[float] = [] # here the new variable that is a list type which contain only floats
     for record in mapped_data: # for element in mapped_data(its a clear list with values that is floats or ints)
         parsed = _parse_number(record.get("value"))  # we parse them through _parse_number, and we took value fron "value" key as an
         if parsed is not None: #argument for this function, and parsed in not None, we add everything that parsed contains into the 'values'list
             values.append(float(parsed))

     if not values: # if there is no values variable, it means that parsed is None, so we return default. idk what defaullt is
         return default

     avg = sum(values) / len(values) # here we count avg time by sum by amount of elements
     return int(avg) if avg.is_integer() else avg # we return avg num as int if avg is integer, but else we return avg if its not an integer


def validate_and_calculate(raw_data: List[RawDataRecord], default: Number = 0) -> Number:
     """Make data set consistent - convert all values into one type, remove record if conversion is not possible. And calculate average temp."""
     return temp_reduce(temp_map(temp_filter(raw_data)), default) # this func is going through all previous and return result
