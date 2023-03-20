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

class HomeForm(HomeFormTemplate):
  def __init__(self, init_offline_mode, **properties):
    # Set Form properties and Data Bindings.
    self.init_components(**properties)
    
    CTconfig.set_offline_mode(init_offline_mode)
    CTconfig.set_home_form(self)
    self.base_title = self.label_title.text
    navigat.go_splash()

  def form_show(self, **event_args):
    """This method is called when the form is shown on the screen"""
    if not CTconfig.is_maintenance_mode():
      if not CTconfig.set_cached_user(None) or not CTconfig.set_cached_op("(None)", "(None)", "(None)", "(None)", "(None)", "(None)"):
        if not CTconfig.require_logged_in_online():
          alert("Uninitialized Status - You Must Log In To Initialize The App")
        else:
          navigat.go_status()
        
      # self.link_status.visible = True

  def click_status(self, **event_args):
    self.call_js('hideSidebarIfModal')
    if CTconfig.is_maintenance_mode():
      alert("Status Settings Disabled During Maintenance Mode")
    else:
      navigat.go_status()

  def click_register(self, **event_args):
    self.call_js('hideSidebarIfModal')
    if CTconfig.is_maintenance_mode():
      alert("Registrations Disabled During Maintenance Mode")
    else:
      navigat.go_registrations()

  def click_tools(self, **event_args):
    self.call_js('hideSidebarIfModal')
    if CTconfig.is_maintenance_mode():
      alert("Tools Disabled During Maintenance Mode")
    else:
      navigat.go_tools()
      
  def link_oo_click(self, **event_args):
    self.call_js('hideSidebarIfModal')
    if CTconfig.is_maintenance_mode():
      alert("Operations Are Locked During Maintenance Mode")
    else:
      navigat.go_status()

  def dd_sp_change(self, **event_args):
    alert("Operation Phase Selections Will Be Available After Onboarding Tasks Are Completed")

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
  
  def click_register_location(self, **event_args):
    self.call_js('hideSidebarIfModal')
    navigat.go_register_location()

  def click_register_asset(self, **event_args):
    self.call_js('hideSidebarIfModal')
    navigat.go_register_asset()

  def click_register_associate(self, **event_args):
    self.call_js('hideSidebarIfModal')
    navigat.go_register_associate()

  def click_biomass_configurator(self, **event_args):
    self.call_js('hideSidebarIfModal')
    navigat.go_biomass_configurator()

  def toggle_activities(self, show_open):
    self.link_charcoal_production.visible = show_open
    self.link_charcoal_storage.visible = show_open
    self.link_biochar_activation.visible = show_open
    self.link_biochar_siting.visible = show_open
    self.spacer_1.visible = show_open
    self.link_register_location.visible = show_open
    self.link_register_asset.visible = show_open
    self.link_register_associate.visible = show_open
    self.link_biomass_configurator.visible = show_open


  def click_login(self, **event_args):
    self.call_js('hideSidebarIfModal')
    user = anvil.users.login_with_form(show_signup_option=False,allow_cancel=True)
    CTconfig.set_cached_user(user)
    self.set_account_state(user)
    navigat.go_splash()

  def click_logout(self, **event_args):
    self.call_js('hideSidebarIfModal')
    anvil.users.logout()
    self.set_account_state(None)
    data_access.logout()
    navigat.go_splash()
    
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
    self.link_register.role = 'selected' if state == 'register' else None
    self.link_user_status.role = 'selected' if state == 'status' else None

  def load_component(self, cmpt):
    self.cp_content.clear()
    self.cp_content.add_component(cmpt)
    # if cmpt == RegisterLocationComponent:
    #   self.column_panel_content.cp_gps.add_component(GPSComponent)

  def set_account_state(self, user):
    if CTconfig.is_offline_mode():
      # TO DO HERE -- fetch __current_user dictionary from cache
      if not CTconfig.is_maintenance_mode() and not CTconfig.set_cached_user(None):
        alert("You must connect and login.")
      # self.link_connect.visible = True
      # self.link_status.visible = False
      ## self.link_logout.visible = False
      ## self.link_login.visible = False
      ## self.link_register.visible = True
    else:
      if not CTconfig.set_cached_user(user):
        self.link_connect.visible = False
        # self.link_status.visible = False
        ## self.link_logout.visible = False
        ## self.link_login.visible = True
        ## self.link_register.visible = True
      else:
        self.link_connect.visible = False
        # self.link_status.visible = True
        ## self.link_logout.visible = True
        ## self.link_login.visible = False
        ## self.link_register.visible = False

  # def column_panel_1_show(self, **event_args):
  #   """This method is called when the column panel is shown on the screen"""
  #   pass

  def link_ds_0_click(self, **event_args):
    CTconfig.def_link_click(0)

  def link_ds_1_click(self, **event_args):
    CTconfig.def_link_click(1)
 
  def link_ds_2_click(self, **event_args):
    CTconfig.def_link_click(2)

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

  






