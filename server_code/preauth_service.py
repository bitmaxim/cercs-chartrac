import anvil.secrets
import anvil.facebook.auth
import anvil.google.auth, anvil.google.drive, anvil.google.mail
from anvil.google.drive import app_files
import anvil.users
import anvil.tables as tables
import anvil.tables.query as q
from anvil.tables import app_tables
import anvil.server

# This is a server module. It runs on the Anvil server,
# rather than in the user's browser.
#
# To allow anvil.server.call() to call functions here, we mark
# them with @anvil.server.callable.
# Here is an example - you can replace it with your own:
#
# @anvil.server.callable
# def say_hello(name):
#   print("Hello, " + name + "!")
#   return 42
#

@anvil.server.callable
def lookup_cic(cic):
  
  try:
    cic_row = app_tables.preauthusers.get(CERCSInvCode=cic)
  except:
    cic_row = None
  
  return cic_row

@anvil.server.callable
def lookup_accountemail(emailaddr):
  
  try:
    ae_row = app_tables.users.get(email=emailaddr)
  except:
    ae_row = None
  
  return ae_row

@anvil.server.callable
def lookup_user_role(project, user):
  
  try:
    pu_row = app_tables.projectsusers.get(Project=project,User=user)
  except:
    pu_row = None
    
  return pu_row

