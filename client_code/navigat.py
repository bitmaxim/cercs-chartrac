import anvil.server
# import anvil.facebook.auth
import anvil.google.auth, anvil.google.drive
from anvil.google.drive import app_files
import anvil.users
import anvil.tables as tables
import anvil.tables.query as q
from anvil.tables import app_tables
import data_access
from . import CTconfig
from CharcoalCollectionComponent import CharcoalCollectionComponent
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
from StatusComponent import StatusComponent
from GPSComponent import GPSComponent
from PilesComponent import PilesComponent
from TransmitComponent import TransmitComponent
from .RestrictedAccessComponent import RestrictedAccessComponent
from .RegisterComponent import RegisterComponent
from QRScannerComponent import QRScannerComponent
from RegisterHHComponent import RegisterHHComponent
from DemoLoginComponent import DemoLoginComponent

def go_charcoal_production():
    # set_title("Charcoal Productiom")
    # set_active_nav('charcoalproduction')
    user = CTconfig.require_account()
    if not user:
      go_splash()
      return
    # elif user['is_restricted'] == True:
    #  form = get_form()
    #  form.load_component(RestrictedAccessComponent())
    else:
      form = CTconfig.get_home_form()
      form.load_component(CharcoalProductionComponent())

def go_charcoal_collection():
    # set_title("Charcoal Collection")
    # set_active_nav('charcoalcollection')
    
    # user = CTconfig.require_account()
    # if not user:
    #   go_splash()
    #   return
    # elif user['is_restricted'] == True:
    #   form = CTconfig.get_home_form()
    #   form.load_component(RestrictedAccessComponent())
    # else:
    form = CTconfig.get_home_form()
    # form.set_id(id)
    CTconfig.set_ord("1")
    form.load_component(CharcoalCollectionComponent(), 1)  
    CTconfig.set_ord("2")
    form.load_component(CharcoalCollectionComponent(), 2)
    CTconfig.set_ord("3")
    form.load_component(CharcoalCollectionComponent(), 3)
    CTconfig.set_ord("1")

def go_qr_scan():
  # set_title("Scan Barcode")
  # set_active_nav('scanbarcode')
  form = CTconfig.get_home_form()
  form.load_component(QRScannerComponent(), 1)

def go_register_hh():
  # set_title("Register HH")
  # set_active_nav('registerhh')
  form = CTconfig.get_home_form()
  form.load_component(RegisterHHComponent(), 1)

def go_demo_login():
  form = CTconfig.get_home_form()
  form.load_component(DemoLoginComponent(), 1)

def go_charcoal_storage(): 
  # set_title("Charcoal Storage")
  # set_active_nav('charcoalstorage')
  user = CTconfig.require_account()
  if not user:
    go_splash()
    return
  elif user['is_restricted'] == True:
    form = CTconfig.get_home_form()
    form.load_component(RestrictedAccessComponent())
  else:
    form = CTconfig.get_home_form()
    form.load_component(CharcoalStorageComponent())

def go_biochar_activation():
    # set_title("Biochar Activation")
    # set_active_nav('biocharactivation')
    user = CTconfig.require_account()
    if not user:
      go_splash()
      return
    elif user['is_restricted'] == True:
      form = CTconfig.get_home_form()
      form.load_component(RestrictedAccessComponent())
    else:
      form = CTconfig.get_home_form()
      form.load_component(BiocharActivationComponent())

def go_biochar_siting():
    
    set_title("Biochar Siting")
    set_active_nav('biocharsiting')
    
    user = CTconfig.require_account()
    if not user:
      go_splash()
      return
    elif user['is_restricted'] == True:
      form = CTconfig.get_home_form()
      form.load_component(RestrictedAccessComponent())
    else:
      form = CTconfig.get_home_form()
      form.load_component(BiocharSitingComponent())

def go_register_location():
    set_title("Register Location")
    set_active_nav('registerlocation')
    
    user = CTconfig.require_account()
    if not user:
      go_splash()
      return
    elif user['is_restricted'] == True:
      form = CTconfig.get_home_form()
      form.load_component(RestrictedAccessComponent())
    else:
      form = CTconfig.get_home_form()
      form.load_component(RegisterLocationComponent())

def go_register_asset():
    set_title("Register Asset")
    set_active_nav('registerasset')
    
    user = CTconfig.require_account()
    if not user:
      go_splash()
      return
    elif user['is_restricted'] == True:
      form = CTconfig.get_home_form()
      form.load_component(RestrictedAccessComponent())
    else:
      form = CTconfig.get_home_form()
      form.load_component(RegisterAssetComponent())

def go_register_associate():
    set_title("Register Associate")
    set_active_nav('registerassociate')
    
    user = CTconfig.require_account()
    if not user:
      go_splash()
      return
    elif user['is_restricted'] == True:
      form = CTconfig.get_home_form()
      form.load_component(RestrictedAccessComponent())
    else:
      form = CTconfig.get_home_form()
      form.load_component(RegisterAssociateComponent())

def go_biomass_configurator():
    set_title("Biomass Configurator")
    set_active_nav('biomassconfigurator')
    
    user = CTconfig.require_account()
    if not user:
      go_splash()
      return
    elif user['is_restricted'] == True:
      form = CTconfig.get_home_form()
      form.load_component(RestrictedAccessComponent())
    else:
      form = CTconfig.get_home_form()
      form.load_component(BiomassConfiguratorComponent())

def go_gps():
  set_title("GPS")
  # set_active_nav('gps')
  form = CTconfig.get_home_form()
  form.load_component(GPSComponent())

def go_transmit():
  set_title("Transmit")
  set_active_nav('transmit')
  user = CTconfig.require_account()
  if not user:
    go_splash()
    return
  # elif user['is_restricted'] == True:
  #   form = get_form()
  #   form.load_component(RestrictedAccessComponent())
  else:
    form = CTconfig.get_home_form()
    form.load_component(TransmitComponent())

def go_piles():
  set_title("Charcoal Piles")
  form = CTconfig.get_home_form()
  form.load_component(PilesComponent())
  
def go_splash():
  set_title(None)
  form = CTconfig.get_home_form()
  form.load_component(SplashComponent(), 0)

def go_status():
  set_title("Status")
  # set_active_nav('status')
  form = CTconfig.get_home_form()
  form.load_component(StatusComponent(), 0)

def go_register():
  set_title("Register Account")
  set_active_nav('register')
        
  user = anvil.users.get_user()
  if not user:
    form = CTconfig.get_home_form()
    form.load_component(RegisterComponent())

def set_active_nav(state):
  form = CTconfig.get_home_form()
  form.set_active_nav(state)

def set_title(text):
  # form = CTconfig.get_home_form()
  # base_title = form.base_title
  # if text:
  #   form.lb_title.text = base_title + " >> " + text
  # else:
  #   form.lb_title.text = base_title
  pass
