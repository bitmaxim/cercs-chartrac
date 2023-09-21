from ._anvil_designer import HomeFormTemplate
from anvil import *
import anvil.server
import anvil.google.auth, anvil.google.drive
from anvil.google.drive import app_files
import anvil.users
import anvil.tables as tables
import anvil.tables.query as q
from anvil.tables import app_tables
from anvil_extras.storage import local_storage
from .. import navigat
from .. import data_access
from .. import CTconfig
# from ..RegisterLocationComponent import RegisterLocationComponent
import time

class HomeForm(HomeFormTemplate):
  # idt=""
  def __init__(self, **properties):
    # Set Form properties and Data Bindings.
    self.init_components(**properties)
    
    CTconfig.set_home_form(self)
    self.base_title = self.lb_title.text
    navigat.go_splash()

  def form_show(self, **event_args):
    """This method is called when the form is shown on the screen"""
    if CTconfig.is_maintenance_mode():
      alert("All Features Locked During Maintenance Mode")
    else:
      # self.link_login_logout.visible = True
      # self.link_status.visible = True
      self.dd_sp.items = CTconfig.get_op_phases()
      if not CTconfig.set_cached_user(None) or not CTconfig.set_cached_op("(None)", "(None)", "(None)", "(None)", "(None)", "(None)"):
        if CTconfig.get_current_user_email() != "(None)":
          self.link_login_logout.icon = "fa:sign-out"
          self.link_login_logout.tooltip = "Logout"
        if not CTconfig.require_logged_in_online():
          alert("Uninitialized Status - You Must Log In To Initialize The App")
      time.sleep(5)
      navigat.go_status()
  
  def click_status(self, **event_args):
    self.call_js('hideSidebarIfModal')
    if CTconfig.is_maintenance_mode():
      alert("All Features Locked During Maintenance Mode")
    elif CTconfig.is_current_user_restricted():
      alert("Your account is not presently authorized to use this feature.")
    else:
      # alert("Access To CERCS™ CharTrac Is Unavailable During Upgrade Operations")
      # return
      navigat.go_status()

  def link_oo_click(self, **event_args):
    self.call_js('hideSidebarIfModal')
    if CTconfig.is_maintenance_mode():
      alert("All Features Locked During Maintenance Mode")
    else:
      if self.link_oo.icon == "fa:folder":
        cached_user_email = CTconfig.get_current_user_email()
        if cached_user_email == "(None)":
          alert("Account Holders Must Be Logged In Before Opening An Operation")
        else:
          if CTconfig.is_current_user_restricted():
            alert("Your Account Is Presently Unathorized For This Action")
          else:
            navigat.go_status()

  def dd_sp_change(self, **event_args):
    op_phase = self.dd_sp.selected_value
    if op_phase != 0:
      alert("({CTconfig.__op_phases[op_phase]}) Operation Phase Currently Unavailable")
      self.dd_sp.selected_value = CTconfig.__op_phases[0]

  def click_charcoal_production(self, **event_args):
    self.call_js('hideSidebarIfModal')
    navigat.go_charcoal_production()

  def click_charcoal_storage(self, **event_args):
    self.call_js('hideSidebarIfModal')
    navigat.go_charcoal_storage()
  
  def click_biochar_activation(self, **event_args):
    self.call_js('hideSidebarIfModal')
    navigat.go_biochar_activation()
  
  def click_biochar_siting(self, **event_args):
    self.call_js('hideSidebarIfModal')
    navigat.go_biochar_siting()

  def setup_ven(self):
    self.link_oo.text = "Senderos FabStoves 2022 La Mucuy"
    self.link_oo.icon = "fa:folder-open"
    self.link_ds_0.text = "Lucymar Pérez"
    self.link_ds_0.visible = True
    self.link_ds_1.text = "Zenovia Toro"
    self.link_ds_1.visible = True
    self.link_ds_2.text = "Nereyda Barrios"
    self.link_ds_2.visible = True
    self.link_login_logout.visible = True
    navigat.go_charcoal_collection()

  def click_login_logout(self, **event_args):
    self.call_js('hideSidebarIfModal')
    # alert("Access To CERCS™ CharTrac Is Unavailable During Upgrade Operations")
    # return
    if CTconfig.is_maintenance_mode():
      alert("Account Login/Logout Features Disabled During Maintenance Mode")
    elif self.link_login_logout.icon == "fa:sign-out":
      c = confirm("Do you wish to log out?")
      # c will be True if the user clicked 'Yes'CTconfig.logout_current_user()
      if c is True:
        self.set_account_state(None)
        self.link_login_logout.icon = "fa:sign-in"
        self.cp_content.clear()
        self.link_oo.text = "Open Operation"
        self.link_oo.icon = "fa:folder"
        self.link_ds_0.text = "(Blank)"
        self.link_ds_0.visible = False
        self.link_ds_1.text = "(Blank)"
        self.link_ds_1.visible = False
        self.link_ds_2.text = "(Blank)"
        self.link_ds_2.visible = False
        # data_access.logout()
        navigat.go_splash()
    else:
      if not CTconfig.set_cached_user(None):
        alert("No user in cache")
      cached_user_email = CTconfig.get_current_user_email()
      # alert(cached_user_email)
      # if there is no cached user, then the device user must log in to select/initialize a project for offline data collection
      if cached_user_email == "(None)":
        if not CTconfig.require_logged_in_online():
          navigat.go_splash()
          return
        else:
          # cached_user_email = CTconfig.get_current_user_email()
          # alert(cached_user_email)
          self.link_login_logout.icon = "fa:sign-out"
          # self.setup_ven()
          # navigat.go_charcoal_collection()
      else:
        # alert(cached_user_email)
        self.link_login_logout.icon = "fa:sign-out"
        # self.setup_ven()
        # navigat.go_charcoal_collection()
      # We know at this point that a cached user exists and the device is either offline or the currently cached user is logged in and the device is online
      # user = anvil.users.login_with_form(show_signup_option=False,allow_cancel=True)
      # CTconfig.set_cached_user(user)
      # self.set_account_state(user)
      # navigat.go_status()
    
  def set_active_nav(self, state):
    # self.link_charcoal_production.role = 'selected' if state == 'charcoalproduction' else None
    # self.link_charcoal_storage.role = 'selected' if state == 'charcoalstorage' else None
    # self.link_biochar_activation.role = 'selected' if state == 'biocharactivation' else None
    # self.link_biochar_siting.role = 'selected' if state == 'biocharsiting' else None
    # self.link_register_location.role = 'selected' if state == 'registerlocation' else None
    # self.link_register_asset.role = 'selected' if state == 'registerasset' else None
    # self.link_register_associate.role = 'selected' if state == 'registerassociate' else None
    # self.link_biomass_configurator.role = 'selected' if state == 'biomassconfigurator' else None
    # self.link_transmit.role = 'selected' if state == 'transmit' else None
    # self.link_gps.role = 'selected' if state == 'gps' else None
    # self.link_register.role = 'selected' if state == 'register' else None
    # self.link_status.role = 'selected' if state == 'status' else None
    pass

  def load_component(self, cmpt, ord):
    if ord < 2:
      # self.cp_content.clear()
      self.content_panel.clear()
    # self.cp_content.add_component(cmpt)
    self.content_panel.add_component(cmpt)

  def set_id(self, id):
    self.idt = id

  def set_account_state(self, user):
    self.link_login_logout.visible = True
    if CTconfig.is_offline_mode():
      if not CTconfig.is_maintenance_mode():
        if not CTconfig.set_cached_user(None):
          self.link_login_logout.icon = "fa:sign-in"
          self.link_login_logout.tooltip = "Login"
          alert("You must connect and login.")
        else:
          self.link_login_logout.icon = "fa:sign-out"
          self.link_login_logout.tooltip = "Logout"
    else:
      if not CTconfig.set_cached_user(user):
        self.link_login_logout.icon = "fa:sign-in"
        self.link_login_logout.tooltip = "Login"
      else:
        self.link_login_logout.icon = "fa:sign-out"
        self.link_login_logout.tooltip = "Logout"

  def link_ds_0_click(self, **event_args):
    # CTconfig.def_link_click(0)
    x = CTconfig.get_ord()
    y = CTconfig.get_ord_cmpt(x)
    y.card_1.visible = False 
    CTconfig.set_ord("1")
    x = CTconfig.get_ord_cmpt("1")
    x.card_1.visible = True

  def link_ds_1_click(self, **event_args):
    # CTconfig.def_link_click(1)
    x = CTconfig.get_ord()
    y = CTconfig.get_ord_cmpt(x)
    y.card_1.visible = False 
    CTconfig.set_ord("2")
    x = CTconfig.get_ord_cmpt("2")
    x.card_1.visible = True
 
  def link_ds_2_click(self, **event_args):
    # CTconfig.def_link_click(2
    x = CTconfig.get_ord()
    y = CTconfig.get_ord_cmpt(x)
    y.card_1.visible = False 
    CTconfig.set_ord("3")
    x = CTconfig.get_ord_cmpt("3")
    x.card_1.visible = True

  def link_ds_3_click(self, **event_args):
    CTconfig.def_link_click(3)

  def link_ds_4_click(self, **event_args):
    CTconfig.def_link_click(4)

  def link_ds_5_click(self, **event_args):
    CTconfig.def_link_click(5)

  def link_ds_6_click(self, **event_args):
    CTconfig.def_link_click(6)

  def link_ds_7_click(self, **event_args):
    CTconfig.def_link_click(7)

  def link_ds_8_click(self, **event_args):
    CTconfig.def_link_click(8)

  def link_ds_9_click(self, **event_args):
    CTconfig.def_link_click(9)
