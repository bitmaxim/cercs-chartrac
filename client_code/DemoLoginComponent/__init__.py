from ._anvil_designer import DemoLoginComponentTemplate
from anvil import *
import anvil.server
import anvil.facebook.auth
import anvil.google.auth, anvil.google.drive
from anvil.google.drive import app_files
import anvil.users
import anvil.tables as tables
import anvil.tables.query as q
from anvil.tables import app_tables
from ..QRScannerComponent import QRScannerComponent
import anvil.js

class DemoLoginComponent(DemoLoginComponentTemplate):
  def __init__(self, **properties):
    # Set Form properties and Data Bindings.
    self.init_components(**properties)

    # Any code you write here will run before the form opens.

  def text_box_1_focus(self, **event_args):
    self.q_rscanner_component_1.btn_scan_click(self.button_1_click)
    # self.q_rscanner_component_1.btn_scan.visible = True
    # self.text_box_1.text = self.q_rscanner_component_1.rcode

  def onScanSuccess_py(self, result):
    alert('Py ' + result)
    # to add code here to return to Home
    
  def onScanError(self, errMsg):
    alert('Py ' + errMsg)

# def form_show(self, **event_args):
#    """This method is called when the HTML panel is shown on the screen"""
#   self.cal

  def button_1_click(self, x):
    """This method is called when the button is clicked"""
    self.text_box_1.text = x
    self.btn_scan_cc_id.text = x
    self.btn_scan_cc_id.icon = "fa:check"
    self.btn_scan_cc_id.foreground = "green"
    self.btn_scan_cc_id.background = "white"
    # self.btn_scan_cc_id.enabled = False

  def btn_scan_cc_id_click(self, **event_args):
    self.q_rscanner_component_1.btn_scan_click(self.button_1_click)
    # self.text_box_1.visible = True

