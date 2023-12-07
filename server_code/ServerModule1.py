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
def add_signature(line1, line2, line3, signature):
  app_tables.signatures.add_row(line1=line1, line2=line2, line3=line3, sig=signature)

@anvil.server.callable
def add_char(line1, line2, line3):
  app_tables.signatures.add_row(line1=line1, line2=line2, line3=line3)