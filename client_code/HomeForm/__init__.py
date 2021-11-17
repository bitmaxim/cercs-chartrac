from ._anvil_designer import HomeFormTemplate
from anvil import *
import anvil.server
import anvil.facebook.auth
import anvil.google.auth, anvil.google.drive
from anvil.google.drive import app_files
import anvil.users
import anvil.tables as tables
import anvil.tables.query as q
from anvil.tables import app_tables
from .. import navigat
from .. import data_access

class HomeForm(HomeFormTemplate):
  def __init__(self, **properties):
    # Set Form properties and Data Bindings.
    self.init_components(**properties)
    # Any code you write here will run when the form opens.
    self.base_title = self.label_title.text
    user = data_access.the_user()
    self.set_account_state(user)
    navigat.home_form = self
    navigat.go_home()
    
  def link_CharTrac_click(self, **event_args):
    navigat.go_CharTrac()
    
  def link_home_click(self, **event_args):
    navigat.go_home()
    
  def link_compare_click(self, **event_args):
    navigat.go_compare()
    
  def link_account_click(self, **event_args):
    navigat.go_account()
    
  def link_register_click(self, **event_args):
    user = anvil.users.signup_with_form(allow_cancel=True)
    self.set_account_state(user)
    navigat.go_home()

  def link_login_click(self, **event_args):
    user = anvil.users.login_with_form(allow_cancel=True)
    self.set_account_state(user)
    navigat.go_home()

  def link_logout_click(self, **event_args):
    anvil.users.logout()
    self.set_account_state(None)
    data_access.logout()
    navigat.go_home()
    
  def link_gps_click(self, **event_args):
    """This method is called when the link is clicked"""
    navigat.go_GPS()

  def set_active_nav(self, state):
    self.link_home.role = 'selected' if state == 'home' else None
    self.link_CharTrac.role = 'selected' if state == 'chartrac' else None
    self.link_compare.role = 'selected' if state == 'compare' else None
    self.link_gps.role = 'selected' if state == 'gps' else None

  def load_component(self, cmpt):
    self.column_panel_content.clear()
    self.column_panel_content.add_component(cmpt)

  def set_account_state(self, user):
    self.link_account.visible = user is not None
    self.link_logout.visible = user is not None
    self.link_login.visible = user is None
    self.link_register.visible = user is None














