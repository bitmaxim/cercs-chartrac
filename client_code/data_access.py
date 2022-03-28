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

def my_measurements():
  global __measurements
  
  if __measurements:
    return __measurements
  
  __measurements = list(anvil.server.call('my_measurements'))
  return __measurements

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

def logout():
  global __user
  
  __user = None
  
def GetUser():
    """If the app is offline then use the cached user email if one exists
      If we're online then login with form and return the user email"""
    if not anvil.server.is_app_online():
        # use the cache
        email = local_storage.get('email')
        print(f'app is offline - using cached user email {email}')
        if email is not None:
          return email
    user = anvil.users.login_with_form()
    while user is None:
      user = anvil.users.login_with_form()
    
    email = user['email']
    print(f'app is online for user - {email}')
    return email