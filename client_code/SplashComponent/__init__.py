from ._anvil_designer import SplashComponentTemplate
from anvil import *
import anvil.server
import anvil.facebook.auth
import anvil.google.auth, anvil.google.drive
from anvil.google.drive import app_files
import anvil.users
import anvil.tables as tables
import anvil.tables.query as q
from anvil.tables import app_tables
from .. import CTconfig
from .. import navigat

class SplashComponent(SplashComponentTemplate):
  def __init__(self, **properties):
    # Set Form properties and Data Bindings.
    self.init_components(**properties)
    self.rt_mm.visible = CTconfig.is_maintenance_mode()
    self.tb_unlock_mm.enabled = CTconfig.is_maintenance_mode()
    self.tb_unlock_mm.visible = CTconfig.is_maintenance_mode()

  def tb_unlock_mm_pressed_enter(self, **event_args):
    """This unlock maintenance mode (mm) method is called when the user presses Enter in this text box"""
    if anvil.server.call('check_unlock_mm', self.tb_unlock_mm.text):
      CTconfig.set_maintenance_mode(False)
      self.rt_mm.visible = False
      self.tb_unlock_mm.visible = False
      self.tb_unlock_mm.enabled = False
      # home_form = CTconfig.get_home_form()
      # home_form.form_show()
      self.grid_panel_view_options.visible = True
      # navigat.go_register()

  def dd_views_change(self, **event_args):
    """This method is called when an item is selected"""
    if self.dd_views.selected_value == "Data Collector (Associate ID: 0006)":
      navigat.go_char_collector("6")
    elif self.dd_views.selected_value == "Data Collector (Associate ID: 0013)":
      navigat.go_char_collector("13")
    elif self.dd_views.selected_value == "Dashboard Component":
      pass
    elif self.dd_views.selected_value == "Manager":
      alert("Manager Demo Unavailable At This Moment")
    elif self.dd_views.selected_value == "Supervisor":
      alert("Supervisor Demo Unavailable At This Moment")
    elif self.dd_views.selected_value == "Register Account (New User)":
      alert("New Demo Account Registrations Unavailable At This Moment")
    else:
      pass

