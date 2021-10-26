from ._anvil_designer import AddMeasurementComponentTemplate
from anvil import *

class AddMeasurementComponent(AddMeasurementComponentTemplate):
  def __init__(self, **properties):
    # Set Form properties and Data Bindings.
    self.init_components(**properties)

    # Any code you write here will run when the form opens.