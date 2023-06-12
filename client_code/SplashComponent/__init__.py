from ._anvil_designer import SplashComponentTemplate
from anvil import *
# import time

class SplashComponent(SplashComponentTemplate):
  def __init__(self, **properties):
    # Set Form properties and Data Bindings.
    self.init_components(**properties)
    # time.sleep(3)
