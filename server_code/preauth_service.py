import anvil.files
from anvil.files import data_files
import anvil.email
import anvil.secrets
import anvil.facebook.auth
import anvil.google.auth, anvil.google.drive, anvil.google.mail
from anvil.google.drive import app_files
import anvil.users
import anvil.tables as tables
import anvil.tables.query as q
from anvil.tables import app_tables
import anvil.server
import anvil.email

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
    cic_row = app_tables.userspreauth.get(CERCSInvCode=cic)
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

@anvil.server.callable
def update_name(email, fname, lname):
  user = lookup_accountemail(email)
  if user != None:
    user['first_name'] = fname
    user['last_name'] = lname
    
@anvil.server.callable
def invalidate_cic(cic):
  cic_row = lookup_cic(cic)
  if cic_row != None:
    cic_row['CERCSInvCode'] = ''
    
@anvil.server.callable
def send_email(address):
    anvil.email.send(
      from_address="no-reply",
      from_name="CERCS CharTrac",
      to=address,
      subject="CERCS Invitation Code",
      html='Paul Anderson, owner of the <b>Biochar Pamoja</b> Project, has invited you to register an account in the <a href="https://chartrac.com">CERCS CharTrac app</a>.<br><br>To register, you must use this CERCS Invitation Code: g79kwxb14',
      text="Paul Anderson, owner of the Biochar Pamoja Project, has invited you to register an account in the CERCS CharTrac app (https://chartrac.com).  To register, you must use this CERCS Invitation Code: g79kwxb14",
    )
  