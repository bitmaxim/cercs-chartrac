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




