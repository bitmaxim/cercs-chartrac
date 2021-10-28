from ._anvil_designer import HomeFormTemplate
from anvil import *
from ..AddMeasurementComponent import AddMeasurementComponent
from ..HomeAnonComponent import HomeAnonComponent
from ..CompareComponent import CompareComponent
from ..AccountComponent import AccountComponent
from ..HomeDetailsComponent import HomeDetailsComponent
from ..SetHeightComponent import SetHeightComponent

class HomeForm(HomeFormTemplate):
  def __init__(self, **properties):
    # Set Form properties and Data Bindings.
    self.init_components(**properties)
    self.link_home_click()
    # Any code you write here will run when the form opens.

  def link_add_click(self, **event_args):
    # self.link_add.role = 'selected'
    self.load_component(AddMeasurementComponent())

  def link_home_click(self, **event_args):
    self.load_component(HomeAnonComponent())

  def link_compare_click(self, **event_args):
    self.load_component(CompareComponent())

  def link_account_click(self, **event_args):
    self.load_component(AccountComponent())

  def link_register_click(self, **event_args):
    """This method is called when the link is clicked"""
    pass

  def link_login_click(self, **event_args):
    """This method is called when the link is clicked"""
    pass

  def link_logout_click(self, **event_args):
    """This method is called when the link is clicked"""
    pass

  def link_gps_click(self, **event_args):
    """This method is called when the link is clicked"""
    pass

  def load_component(self, cmpt):
    self.column_panel_content.clear()
    self.column_panel_content.add_component(cmpt)










