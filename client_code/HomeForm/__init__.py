from ._anvil_designer import HomeFormTemplate
from anvil import *
from ..AddMeasurementComponent import AddMeasurementComponent

class HomeForm(HomeFormTemplate):
  def __init__(self, **properties):
    # Set Form properties and Data Bindings.
    self.init_components(**properties)
    self.link_add_click()
    # Any code you write here will run when the form opens.

  def link_add_click(self, **event_args):
    cmpt = AddMeasurementComponent()
    self.link_add.role = 'selected'
    self.column_panel_content.clear()
    self.column_panel_content.add_component(cmpt)

  def link_home_click(self, **event_args):
    """This method is called when the link is clicked"""
    pass

  def link_compare_click(self, **event_args):
    """This method is called when the link is clicked"""
    pass

  def link_account_click(self, **event_args):
    """This method is called when the link is clicked"""
    pass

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











