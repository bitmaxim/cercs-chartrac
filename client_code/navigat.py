import anvil.server
import anvil.facebook.auth
import anvil.google.auth, anvil.google.drive
from anvil.google.drive import app_files
import anvil.users
import anvil.tables as tables
import anvil.tables.query as q
from anvil.tables import app_tables
import data_access
# This is a module.
# You can define variables and functions here, and use them from any form. For example, in a top-level form:
#
#    from . import Module1
#
#    Module1.say_hello()
#

from CharcoalProductionComponent import CharcoalProductionComponent
from BiomassConfiguratorComponent import BiomassConfiguratorComponent
from HomeAnonComponent import HomeAnonComponent
from CompareComponent import CompareComponent
from AccountComponent import AccountComponent
from HomeDetailsComponent import HomeDetailsComponent
from SetHeightComponent import SetHeightComponent
from GPSComponent import GPSComponent

home_form = None

def get_form():
  if home_form is None:
    raise Exception("You must set the home form first.")
    
  return home_form

def go_charcoal_production():
    set_title("Charcoal Productiom")
    set_active_nav('charcoalproduction')
    
    user = require_account()
    if not user:
      go_home()
      return
    
    form = get_form()
    form.load_component(CharcoalProductionComponent())

def go_biomassconfigurator():
    set_title("Biomass Configurator")
    set_active_nav('biomassconfigurator')
    
    user = require_account()
    if not user:
      go_home()
      return
    
    form = get_form()
    form.load_component(BiomassConfiguratorComponent())


def go_home():
    set_title("")
    set_active_nav('home')
    form = get_form()
    user = anvil.users.get_user()
    if user:
      form.load_component(HomeDetailsComponent())
    else:
      form.load_component(HomeAnonComponent())

def go_compare():
    set_title("Compare")
    set_active_nav('compare')
        
    user = require_account()
    if not user:
      go_home()
      return
    
    form = get_form()
    form.load_component(CompareComponent())

def go_GPS():
  set_title("GPS")
  set_active_nav('gps')
  user = require_account()
  if not user:
    go_home()
    return
  form = get_form()
  form.load_component(GPSComponent())
  
def go_account():
    set_title("Your Account")
    set_active_nav('account')
        
    user = require_account()
    if not user:
      go_home()
      return
    
    form = get_form()
    form.load_component(AccountComponent())

def set_active_nav(state):
  form = get_form()
  form.set_active_nav(state)

def set_title(text):
  form = get_form()
  base_title = form.base_title
  if text:
    form.label_title.text = base_title + " >> " + text
  else:
    form.label_title.text = base_title

def require_account():
  user = data_access.the_user()
  if user:
    return user
  
  user = anvil.users.login_with_form(allow_cancel=True)
  form = get_form()
  form.set_account_state(user)
  return user
  
