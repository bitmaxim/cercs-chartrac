from ._anvil_designer import QRScannerComponentTemplate
from anvil import *
import anvil.server
# import anvil.facebook.auth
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
    self.rcode = ""

  def onScanSuccess_py(self, result):
    # alert('FabStove ' + result)
    # to add code here to return to Home
    self.rcode = result
    self.x(result)

  def onScanError(self, errMsg):
    alert('Py ' + errMsg)

  def form_show(self, **event_args):
    """This method is called when the HTML panel is shown on the screen"""
    # self.call_js('scanQrCodeHtml5')
    pass

#  def btn_scan_click(self, **event_args):
  def btn_scan_click(self, x):
    self.x = x
    self.call_js('scanQrCodeHtml5')

