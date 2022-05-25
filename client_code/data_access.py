import anvil.users
import anvil.server
from anvil_extras.storage import local_storage
from datetime import datetime, timezone
import anvil.facebook.auth
import anvil.google.auth, anvil.google.drive
from anvil.google.drive import app_files
import anvil.tables as tables
import anvil.tables.query as q
from anvil.tables import app_tables
# This is a module.
# You can define variables and functions here, and use them from any form. For example, in a top-level form:
#
#    from . import Module1
#
#    Module1.say_hello()
#
__measurements = []
__user = None
__user_projects = []
__user_roles = []

def my_measurements():
  global __measurements
  
  if __measurements:
    return __measurements
  
  __measurements = list(anvil.server.call('my_measurements'))
  return __measurements

def my_projects():
  global __user_projects
  
  if __user_projects:
    return __user_projects
  
  __user_projects = list(anvil.server.call('my_projects'))
  return __user_projects


def add_measurement(record_date, weight_in_pounds, resting_heart_rate):
  global __measurements
  
  __measurements = []
  anvil.server.call('add_measurement', record_date, weight_in_pounds, resting_heart_rate)

def the_user():
  global __user
  
  if __user:
    return __user
  
  __user = anvil.users.get_user()
  return __user

def curr_user_dev_restricted():
  user = anvil.users.get_user()
  
  return user['dev_restricted']

def logout():
  global __user
  
  __user = None
  
def checkInt(str):
  try:
    int(str)
    return True
  except ValueError:
    return False