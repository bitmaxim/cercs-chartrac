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
  def __init__(self, init_mode, **properties):
    # Set Form properties and Data Bindings.
    self.init_components(**properties)
    # Any code you write here will run when the form opens.
    # if not anvil.server.is_app_online():
    #   alert("Here 1")
    #   CTconfig.set_online_now(False)
    # else:
    #   anvil.server.call('test_online')
    navigat.set_home_form(self)
    if init_mode == "StartUpMode":
      CTconfig.set_offline_mode(True)
      CTconfig.set_cached_user(None)
      
    self.base_title = self.label_title.text
    navigat.go_splash()
    # if not data_access.is_app_online():
       # local_storage['unsaved_data'] = data
    #   alert("Offline (Data Collection Only)")
    #  self.load_component(HomeAnonComponent())
    # else:
    #  self.load_component(HomeDetailsComponent())

  def form_show(self, **event_args):
    """This method is called when the form is shown on the screen"""
    self.set_account_state(user = None)
  
  def click_charcoal_production(self, **event_args):
    self.call_js('hideSidebarIfModal')
    if CTconfig.is_dev_mode():
      t = TextBox(placeholder="")
      alert(content=t, title="Unauthorized Access")
      if not CTconfig.checkdac(t.text):
        return
    navigat.go_charcoal_production()
    # if data_access.curr_user_dev_restricted:
    #  alert("Access Restricted")
    #  navigat.go_home()
    #  return
    
  
  def click_charcoal_storage(self, **event_args):
    self.call_js('hideSidebarIfModal')
    if CTconfig.is_dev_mode():
      t = TextBox(placeholder="")
      alert(content=t, title="Unauthorized Access")
      if not CTconfig.checkdac(t.text):
        return
    
    navigat.go_charcoal_storage()
  
  def click_biochar_activation(self, **event_args):
    self.call_js('hideSidebarIfModal')
    if CTconfig.is_dev_mode():
      t = TextBox(placeholder="")
      alert(content=t, title="Unauthorized Access")
      if not CTconfig.checkdac(t.text):
        return
    
    navigat.go_biochar_activation()
  
  def click_biochar_siting(self, **event_args):
    self.call_js('hideSidebarIfModal')
    if CTconfig.is_dev_mode():
      t = TextBox(placeholder="")
      alert(content=t, title="Unauthorized Access")
      if not CTconfig.checkdac(t.text):
        return
    
    navigat.go_biochar_siting()
  
  def click_register_location(self, **event_args):
    self.call_js('hideSidebarIfModal')
    # if CTconfig.is_dev_mode():
    #   t = TextBox(placeholder="")
    #   alert(content=t, title="Unauthorized Access")
    #   if not CTconfig.checkdac(t.text):
    #     return
    navigat.go_register_location()

  def click_register_asset(self, **event_args):
    self.call_js('hideSidebarIfModal')
    if CTconfig.is_dev_mode():
      t = TextBox(placeholder="")
      alert(content=t, title="Unauthorized Access")
      if not CTconfig.checkdac(t.text):
        return
    navigat.go_register_asset()

  def click_register_associate(self, **event_args):
    self.call_js('hideSidebarIfModal')
    if CTconfig.is_dev_mode():
      t = TextBox(placeholder="")
      alert(content=t, title="Unauthorized Access")
      if not CTconfig.checkdac(t.text):
        return
    navigat.go_register_associate()

  def click_biomass_configurator(self, **event_args):
    self.call_js('hideSidebarIfModal')
    if CTconfig.is_dev_mode():
      t = TextBox(placeholder="")
      alert(content=t, title="Unauthorized Access")
      if not CTconfig.checkdac(t.text):
        return
    navigat.go_biomass_configurator()

  def click_gps(self, **event_args):
    self.call_js('hideSidebarIfModal')
    navigat.go_gps()

  def toggle_activities(self):
    if self.link_select_activity.icon == "fa:chevron-right":
      show_open = True
      self.link_select_activity.icon = "fa:chevron-down"
      self.link_select_activity.bold = True
    else:
      show_open = False
      self.link_select_activity.icon = "fa:chevron-right"
      self.link_select_activity.bold = False
    self.link_charcoal_production.visible = show_open
    self.link_charcoal_storage.visible = show_open
    self.link_biochar_activation.visible = show_open
    self.link_biochar_siting.visible = show_open
    self.spacer_1.visible = show_open
    self.link_register_location.visible = show_open
    self.link_register_asset.visible = show_open
    self.link_register_associate.visible = show_open
    self.link_biomass_configurator.visible = show_open
    
  def click_link_select_activity(self, **event_args):
    # self.call_js('hideSidebarIfModal')
    # navigat.go_transmit()
    if CTconfig.is_maintenance_mode() and not CTconfig.is_current_user_developer():
      alert("App is undergoing maintenance; please try again later.")
    else:
      self.toggle_activities()


  def click_status(self, **event_args):
    self.call_js('hideSidebarIfModal')
    if CTconfig.is_maintenance_mode() and not CTconfig.is_current_user_developer():
      alert("Status Settings Are Restricted During Maintenance Mode")
    else:
      navigat.go_status()
    
 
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
    self.link_charcoal_production.role = 'selected' if state == 'charcoalproduction' else None
    self.link_charcoal_storage.role = 'selected' if state == 'charcoalstorage' else None
    self.link_biochar_activation.role = 'selected' if state == 'biocharactivation' else None
    self.link_biochar_siting.role = 'selected' if state == 'biocharsiting' else None
    self.link_register_location.role = 'selected' if state == 'registerlocation' else None
    self.link_register_asset.role = 'selected' if state == 'registerasset' else None
    self.link_register_associate.role = 'selected' if state == 'registerassociate' else None
    self.link_biomass_configurator.role = 'selected' if state == 'biomassconfigurator' else None
    # self.link_transmit.role = 'selected' if state == 'transmit' else None
    # self.link_gps.role = 'selected' if state == 'gps' else None
    self.link_register.role = 'selected' if state == 'register' else None
    self.link_status.role = 'selected' if state == 'status' else None

  def load_component(self, cmpt):
    self.column_panel_content.clear()
    self.column_panel_content.add_component(cmpt)
    # if cmpt == RegisterLocationComponent:
    #   self.column_panel_content.cp_gps.add_component(GPSComponent)

  def set_account_state(self, user):
    if CTconfig.is_offline_mode():
      # TO DO HERE -- fetch __current_user dictionary from cache
      if not CTconfig.is_maintenance_mode() and not CTconfig.set_cached_user(None):
        alert("You must connect and login.")
      # self.link_connect.visible = True
      # self.link_status.visible = False
      self.link_logout.visible = False
      self.link_login.visible = False
      self.link_register.visible = False
    else:
      if not CTconfig.set_cached_user(user):
        self.link_connect.visible = False
        # self.link_status.visible = False
        self.link_logout.visible = False
        self.link_login.visible = True
        self.link_register.visible = False
      else:
        self.link_connect.visible = False
        # self.link_status.visible = True
        self.link_logout.visible = True
        self.link_login.visible = False
        self.link_register.visible = False

  def column_panel_1_show(self, **event_args):
    """This method is called when the column panel is shown on the screen"""
    pass

  def click_register(self, **event_args):
    self.call_js('hideSidebarIfModal')
    navigat.go_register()
    user=data_access.the_user()
    self.set_account_state(user)
    # navigat.home_form = self
    # navigat.go_home()

  def link_connect_click(self, **event_args):
    self.call_js('hideSidebarIfModal')
    if confirm("Does This Device Currently Have An Active Internet Connection?"):
      if CTconfig.test_online_now():
        
        user = anvil.users.login_with_form(show_signup_option=False,allow_cancel=True)
        if CTconfig.set_cached_user(user):
          CTconfig.set_offline_mode(False)
          
        else:
           CTconfig.set_offline_mode(True)
        if not (user is None):
          if CTconfig.is_maintenance_mode() and not user['is_developer']:
            alert("App is undergoing maintenance; please try again later.")
            self.link_connect.visible = True
            self.link_status.visible = True
            self.link_logout.visible = False
            self.link_login.visible = False
            self.link_register.visible = False
          else:
            self.set_account_state(user) 
            if not user['is_restricted']:
              self.click_load_project()
              self.link_load_project.visible = True
              # self.spacer_1.visible = True
              # self.link_register_location.visible = True
              # self.link_register_asset.visible = True
              # self.link_register_associate.visible = True
              # self.link_biomass_configurator.visible = True
              # self.link_gps.visible = True
              # self.link_transmit.visible = True
      else:
        alert("Internet Connection Not Detected")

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




 

 













