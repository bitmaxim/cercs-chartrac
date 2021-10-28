from ._anvil_designer import HomeFormTemplate
from anvil import *
from .. import navigation

class HomeForm(HomeFormTemplate):
  def __init__(self, **properties):
    # Set Form properties and Data Bindings.
    self.init_components(**properties)
    # Any code you write here will run when the form opens.
    self.base_title = self.label_title.text
    navigation.home_form = self
    navigation.go_home()
    
  def link_add_click(self, **event_args):
    navigation.go_add()
    
  def link_home_click(self, **event_args):
    navigation.go_home()
    
  def link_compare_click(self, **event_args):
    navigation.go_compare()
    
  def link_account_click(self, **event_args):
    navigation.go_account()
    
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










