import anvil.server
import anvil.facebook.auth
import anvil.google.auth, anvil.google.drive
from anvil.google.drive import app_files
import anvil.users
import anvil.tables as tables
import anvil.tables.query as q
from anvil.tables import app_tables
import data_access
from . import CTconfig
from CharcoalProductionComponent import CharcoalProductionComponent
from CharcoalStorageComponent import CharcoalStorageComponent
from BiocharActivationComponent import BiocharActivationComponent
from BiocharSitingComponent import BiocharSitingComponent
from RegisterLocationComponent import RegisterLocationComponent
from RegisterAssetComponent import RegisterAssetComponent
from RegisterAssociateComponent import RegisterAssociateComponent
from BiomassConfiguratorComponent import BiomassConfiguratorComponent
from SplashComponent import SplashComponent
from AccountComponent import AccountComponent
from LoadProjectComponent import LoadProjectComponent
from GPSComponent import GPSComponent
from TransmitComponent import TransmitComponent
from .RestrictedAccessComponent import RestrictedAccessComponent
from .RegisterComponent import RegisterComponent

__home_form = None

def set_home_form(home_form):
  global __home_form

  __home_form = home_form

def get_home_form():
  global __home_form
  
  if __home_form is None:
    raise Exception("You must set the home form first.")
  return __home_form

def go_charcoal_production():
    
    set_title("Charcoal Productiom")
    set_active_nav('charcoalproduction')
    user = require_account()
    if not user:
      go_splash()
      return
    # elif user['is_restricted'] == True:
    #  form = get_form()
    #  form.load_component(RestrictedAccessComponent())
    else:
      form = get_home_form()
      form.load_component(CharcoalProductionComponent())

def go_charcoal_storage():
    
    set_title("Charcoal Storage")
    set_active_nav('charcoalstorage')
    
    user = require_account()
    if not user:
      go_splash()
      return
    elif user['is_restricted'] == True:
      form = get_home_form()
      form.load_component(RestrictedAccessComponent())
    else:
      form = get_home_form()
      form.load_component(CharcoalStorageComponent())

def go_biochar_activation():
    
    set_title("Biochar Activation")
    set_active_nav('biocharactivation')
    
    user = require_account()
    if not user:
      go_splash()
      return
    elif user['is_restricted'] == True:
      form = get_home_form()
      form.load_component(RestrictedAccessComponent())
    else:
      form = get_home_form()
      form.load_component(BiocharActivationComponent())

def go_biochar_siting():
    
    set_title("Biochar Siting")
    set_active_nav('biocharsiting')
    
    user = require_account()
    if not user:
      go_splash()
      return
    elif user['is_restricted'] == True:
      form = get_home_form()
      form.load_component(RestrictedAccessComponent())
    else:
      form = get_home_form()
      form.load_component(BiocharSitingComponent())

def go_register_location():
    set_title("Register Location")
    set_active_nav('registerlocation')
    
    user = require_account()
    if not user:
      go_splash()
      return
    elif user['is_restricted'] == True:
      form = get_home_form()
      form.load_component(RestrictedAccessComponent())
    else:
      form = get_home_form()
      form.load_component(RegisterLocationComponent())

def go_register_asset():
    set_title("Register Asset")
    set_active_nav('registerasset')
    
    user = require_account()
    if not user:
      go_splash()
      return
    elif user['is_restricted'] == True:
      form = get_home_form()
      form.load_component(RestrictedAccessComponent())
    else:
      form = get_home_form()
      form.load_component(RegisterAssetComponent())

def go_register_associate():
    set_title("Register Associate")
    set_active_nav('registerassociate')
    
    user = require_account()
    if not user:
      go_splash()
      return
    elif user['is_restricted'] == True:
      form = get_home_form()
      form.load_component(RestrictedAccessComponent())
    else:
      form = get_home_form()
      form.load_component(RegisterAssociateComponent())

def go_biomass_configurator():
    set_title("Biomass Configurator")
    set_active_nav('biomassconfigurator')
    
    user = require_account()
    if not user:
      go_splash()
      return
    elif user['is_restricted'] == True:
      form = get_home_form()
      form.load_component(RestrictedAccessComponent())
    else:
      form = get_home_form()
      form.load_component(BiomassConfiguratorComponent())

def go_gps():
  set_title("GPS")
  set_active_nav('gps')
  user = require_account()
  if not user:
    go_splash()
    return
  elif user['is_restricted'] == True:
    form = get_home_form()
    form.load_component(RestrictedAccessComponent())
  else:
    form = get_home_form()
    form.load_component(GPSComponent())

def go_transmit():
  set_title("Transmit")
  set_active_nav('transmit')
  user = require_account()
  if not user:
    go_splash()
    return
  # elif user['is_restricted'] == True:
  #   form = get_form()
  #   form.load_component(RestrictedAccessComponent())
  else:
    form = get_home_form()
    form.load_component(TransmitComponent())

def go_splash():
  form = get_home_form()
  # user = data_access.the_user()
  form.load_component(SplashComponent())

def go_maintenance():
  form = get_home_form()
  # user = data_access.the_user()
  form.load_component(AppMaintenanceForm())

def go_load_project():
  set_title("Load Project")
  set_active_nav('loadproject')
  form = get_home_form()
  user = data_access.the_user()
  if user:
    form.load_component(LoadProjectComponent())
  else:
    form.load_component(SplashComponent())

def go_account():
  set_title("Your Account")
  set_active_nav('account')
        
  # user = require_account()
  # if not user:
  #   go_home()
  #   return
  form = get_home_form()
  form.load_component(AccountComponent())

def go_register():
  set_title("Register Account")
  set_active_nav('register')
        
  user = anvil.users.get_user()
  if not user:
    form = get_home_form()
    form.load_component(RegisterComponent())

def set_active_nav(state):
  form = get_home_form()
  form.set_active_nav(state)

def set_title(text):
  form = get_home_form()
  base_title = form.base_title
  if text:
    form.label_title.text = base_title + " >> " + text
  else:
    form.label_title.text = base_title

def require_account():
  user = None
  if CTconfig.is_offline_mode():
    pass
    # get account from cache
  else:
    if CTconfig.test_online_now():
      user = data_access.the_user()
      if user is None:
        user = anvil.users.login_with_form(show_signup_option=False,allow_cancel=True)
        form = get_home_form()
        form.set_account_state(user)
  return user
