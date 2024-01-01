import anvil.users
import anvil.server
from anvil_extras.storage import local_storage
from datetime import datetime, timezone
# import anvil.facebook.auth
import anvil.google.auth, anvil.google.drive
from anvil.google.drive import app_files
import anvil.tables as tables
import anvil.tables.query as q
from anvil.tables import app_tables
from . import CTconfig
# import re module
 
# re module provides support
# for regular expressions
import re as re

# This is a module.
# You can define variables and functions here, and use them from any form. For example, in a top-level form:
#
#    from . import Module1
#
#    Module1.say_hello()
#

__measurements = []
__user = None
__user_name = ""
__user_email = ""
__user_projects = []
__user_roles = []

def set_app_online_status(status):
  global __app_online
  
  __app_online = status


def reset_measurements():
  global __measurements
  
  __measurements = []

def get_cur_user_project():
  global __cur_user_project
  
  return __cur_user_project

def my_measurements(project):
  global __app_online
  global __measurements
  
  if __measurements:
    return __measurements
  if __app_online:
    __measurements = list(anvil.server.call('my_measurements', project))
  else:
    __measurements = []
  return __measurements

def my_projects():
  global __app_online
  global __user_projects
  
  if __user_projects:
    return __user_projects
  if __app_online:
    __user_projects = list(anvil.server.call('my_projects'))
  else:
    __user_projects = []
  return __user_projects

def add_ven(rt_hh, lat, lon, dc, opname, csid, bft, cw, img, imgfn, dt, tm):
  anvil.server.call('add_ven', rt_hh, lat, lon, dc, opname, csid, bft, cw, img, imgfn, dt, tm)

def add_measurement(record_date, weight_in_pounds, resting_heart_rate, x):
  global __app_online
  global __measurements
  
  __measurements = []
  # if __app_online:
  return anvil.server.call('add_measurement', record_date, weight_in_pounds, resting_heart_rate, x)
  # else:
  #   pass

def add_location(loctype, project, locshortname, locdesc, loclat, loclon, regdate, photo1, photo2, namephoto1, namephoto2):
  global __app_online
  
  if __app_online:
    anvil.server.call('add_location', loctype, project, locshortname, locdesc, loclat, loclon, regdate, photo1, photo2, namephoto1, namephoto2)
  return False

def add_pile(sos, digits, latitude, longitude, logged_date, logged_time):
  global __app_online
  
  # if __app_online:
  anvil.server.call('add_pile', sos, digits, latitude, longitude, logged_date, logged_time)
  return False

def add_associate(fn, ln, uid, adddate):
  anvil.server.call('add_associate', fn, ln, uid, adddate)
  return False

def the_user():
  global __user
  
  if CTconfig.is_offline_mode():
    # __user = get user from cache
    return __user
  else:
    if __user:
      return __user
    # if CTconfig.test_online_now():
    __user = anvil.server.call('get_user')
    return __user

def curr_user_dev_restricted():
  global __app_online
  
  if __app_online:
    user = the_user()
    if user:
      return user['is_restricted']
  return True

def logout():
  global __user
  
  __user = None
  
def checkInt(str):
  try:
    int(str)
    return True
  except ValueError:
    return False
  
def checkValidPW(s):
  l, u, p, d = 0, 0, 0, 0
  if (len(s) >= 8):
    for i in s:
        # counting lowercase alphabets 
        if (i.islower()):
            l+=1            
        # counting uppercase alphabets
        if (i.isupper()):
            u+=1            
        # counting digits
        if (i.isdigit()):
            d+=1            
        # counting the mentioned special characters
        # if(i=='@'or i=='$' or i=='_'):
        #     p+=1           
  # if (l>=1 and u>=1 and p>=1 and d>=1 and l+p+u+d==len(s)):
  if (l>=1 and u>=1 and d>=1 and l+u+d==len(s)):
    return True
  else:
    return False
  
def checkValidEmail(s):
# Python program to validate an Email
 
# Make a regular expression
# for validating an Email
  regex = r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b'
 
# Define a function for
# for validating an Email
 
    # pass the regular expression
    # and the string into the fullmatch() method
    
  if(re.search(regex, s)):
    return True
  else:
    return False
 