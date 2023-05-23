from ._anvil_designer import QRScannerComponentTemplate
from anvil import *
import anvil.server
import anvil.facebook.auth
import anvil.google.auth, anvil.google.drive
from anvil.google.drive import app_files
import anvil.users
import anvil.tables as tables
import anvil.tables.query as q
from anvil.tables import app_tables
import anvil.js
from .. import CTconfig

class QRScannerComponent(QRScannerComponentTemplate):
  def __init__(self, **properties):
    # Set Form properties and Data Bindings.
    self.init_components(**properties)
    # self.fform = CTconfig.get_home_form()
    # self.fform.rcode = ""

  def onScanSuccess_py(self, result):
    alert('FabStove ' + result)
    # to add code here to return to Home
    # self.fform.rcode = result
    
  def onScanError(self, errMsg):
    alert('Py ' + errMsg)

  def form_show(self, **event_args):
    """This method is called when the HTML panel is shown on the screen"""
    self.call_js('scanQrCodeHtml5')

  def button_1_click(self, **event_args):
    self.call_js('scanQrCodeHtml5')
