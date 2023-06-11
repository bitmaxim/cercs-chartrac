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
import time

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
      home_form = CTconfig.get_home_form()
      # home_form.link_login_logout.visible = True
      # home_form.link_status.visible = True
      home_form.dd_sp.items = CTconfig.get_op_phases()
      home_form.link_oo.text = "Senderos FabStoves 2022 La Mucuy"
      home_form.link_oo.icon = "fa:folder-open"
      home_form.link_ds_0.text = "Lucimar Pérez"
      home_form.link_ds_0.visible = True
      home_form.link_ds_1.text = "Zenovia Toro"
      home_form.link_ds_1.visible = True
      home_form.link_ds_2.text = "Nereida Cardoza"
      home_form.link_ds_2.visible = True
      home_form.link_login_logout.visible = True
      
      # if not CTconfig.set_cached_user(None) or not CTconfig.set_cached_op("(None)", "(None)", "(None)", "(None)", "(None)", "(None)"):
      #   if CTconfig.get_current_user_email() != "(None)":
      #     home_form.link_login_logout.icon = "fa:sign-out"
      #     home_form.link_login_logout.tooltip = "Logout"
      #   if not CTconfig.require_logged_in_online():
      #     alert("Uninitialized Status - You Must Log In To Initialize The App")
      # time.sleep(3)
      # navigat.go_charcoal_collection()
