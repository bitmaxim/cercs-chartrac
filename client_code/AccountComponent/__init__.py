from ._anvil_designer import AccountComponentTemplate
from anvil import *
import anvil.server
import anvil.facebook.auth
import anvil.google.auth, anvil.google.drive
from anvil.google.drive import app_files
import anvil.users
import anvil.tables as tables
import anvil.tables.query as q
from anvil.tables import app_tables
from anvil_extras.storage import local_storage
from datetime import datetime, timezone

class AccountComponent(AccountComponentTemplate):
  def __init__(self, **properties):
    # Set Form properties and Data Bindings.
    self.init_components(**properties)

    # Any code you write here will run when the form opens.def get_login_email():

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
    
    self.user_email.text = user['email']
    print(f'app is online for user - {self.user_email.text}')
    if user['first_name'] is None or len(user['first_name'])<1 or user['last_name'] is None or len(user['last_name'])<1:
        self.fill_in_name.visible = True
    

  def button_no_click(self, **event_args):
    """This method is called when the button is clicked"""
    anvil.users.logout()
    self.set_account_state(None)
    data_access.logout()
    navigat.go_home()

  