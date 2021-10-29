import anvil.facebook.auth
import anvil.google.auth, anvil.google.drive
from anvil.google.drive import app_files
import anvil.users
import anvil.tables as tables
import anvil.tables.query as q
from anvil.tables import app_tables
# This is a module.
# You can define variables and functions here, and use them from any form. For example, in a top-level form:
#
#    from . import Module1
#
#    Module1.say_hello()
#

from AddMeasurementComponent import AddMeasurementComponent
from HomeAnonComponent import HomeAnonComponent
from CompareComponent import CompareComponent
from AccountComponent import AccountComponent
from HomeDetailsComponent import HomeDetailsComponent
from SetHeightComponent import SetHeightComponent

home_form = None

def get_form():
  if home_form is None:
    raise Exception("You must set the home form first.")
    
  return home_form

def go_add():
    set_title("Add Measurement")
    set_active_nav('add')
    form = get_form()
    form.load_component(AddMeasurementComponent())

def go_home():
    set_title("")
    set_active_nav('home')
    form = get_form()
    form.load_component(HomeAnonComponent())

def go_compare():
    set_title("Compare")
    set_active_nav('compare')
    form = get_form()
    form.load_component(CompareComponent())

def go_account():
    set_title("Your Account")
    set_active_nav('account')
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
