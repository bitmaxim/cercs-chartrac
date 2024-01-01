from ._anvil_designer import DemoLoginComponentTemplate
from anvil import *
import anvil.server
# import anvil.facebook.auth
import anvil.google.auth, anvil.google.drive
from anvil.google.drive import app_files
import anvil.users
import anvil.tables as tables
import anvil.tables.query as q
from anvil.tables import app_tables
from ..QRScannerComponent import QRScannerComponent
import anvil.js
import time
from .. import CTconfig
from .. import data_access
from .. import navigat
from anvil_extras.storage import local_storage
from datetime import datetime, timezone

class DemoLoginComponent(DemoLoginComponentTemplate):
  def __init__(self, **properties):
    # Set Form properties and Data Bindings.
    self.init_components(**properties)
    self.valid_ids = ["CC90501", "CC90503", "CC90505", "CC90507", "CC90509", "CC90513", "CC90515", "CC90517", "CC90519", "CC90701"]

  def form_show(self, **event_args):
    if CTconfig.check_demo_user():
      self.setup_ven()

  def text_box_1_focus(self, **event_args):
    # self.q_rscanner_component_1.btn_scan_click(self.set_cc_id)
    # self.q_rscanner_component_1.btn_scan.visible = True
    # self.text_box_1.text = self.q_rscanner_component_1.rcode
    pass

  def onScanSuccess_py(self, result):
    alert('Py ' + result)
    # to add code here to return to Home
    
  def onScanError(self, errMsg):
    alert('Py ' + errMsg)
  
  def setup_ven(self):
    home_form = CTconfig.get_home_form()
    home_form.link_oo.text = "Demonstration"
    home_form.link_oo.icon = "fa:folder-open"
    home_form.link_ds_0.text = "Maria Pérez"
    home_form.link_ds_0.visible = True
    home_form.link_ds_1.text = "Christine Cole"
    home_form.link_ds_1.visible = True
    home_form.link_ds_2.text = "Amélie Sauveterre"
    home_form.link_ds_2.visible = True
    # home_form.link_login_logout.visible = True
    
    navigat.go_charcoal_collection()

# def form_show(self, **event_args):
#    """This method is called when the HTML panel is shown on the screen"""
#   self.cal

  def set_cc_id(self, x):
    """This method is called when the button is clicked"""
    if x in self.valid_ids:
      self.btn_scan_cc_id.icon = ""
      self.btn_scan_cc_id.foreground = "green"
      self.tb_vc.text = ""
      self.tb_vc.visible = True
      self.tb_vc.focus()
    else:
      self.btn_scan_cc_id.icon = "fa:times"
      self.btn_scan_cc_id.foreground = "red"
    # self.text_box_1.text = x
    self.btn_scan_cc_id.text = x
    self.btn_scan_cc_id.background = "white"
    # self.btn_scan_cc_id.enabled = False

  def btn_scan_cc_id_click(self, **event_args):
    self.tb_fn.visible = False
    self.tb_ln.visible = False
    self.tb_ea.visible = False
    self.btn_scan_cc_id.icon = ""
    self.btn_scan_cc_id.foreground = "theme:Primary 500"
    self.btn_scan_cc_id.text = "SCAN CC ID"
    self.q_rscanner_component_1.btn_scan_click(self.set_cc_id)
    # self.text_box_1.visible = True

  def tb_vc_change(self, **event_args):
    """This method is called when the text in this text box is edited"""
    if self.tb_vc.text == "7813":
      self.btn_scan_cc_id.icon = "fa:check"
      self.tb_vc.visible = False 
      time.sleep(1)
      self.tb_fn.visible = True
      self.tb_fn.focus()
      self.tb_fn.text = ""
      self.tb_ln.visible = True
      self.tb_ea.visible = True
      self.btn_submit.visible = True

  def btn_submit_click(self, **event_args):
    if self.tb_fn.text == "":
      self.lbl_submit.text = "First Name Required"
      self.lbl_submit.visible = True
      self.tb_fn.border = "solid red 2px"
      self.tb_fn.focus()
      return
    else:
      self.lbl_submit.text = ""
      self.lbl_submit.visible = False
      self.tb_fn.border = ""
    if self.tb_ln.text == "":
      self.lbl_submit.text = "Last Name Required"
      self.lbl_submit.visible = True
      self.tb_ln.border = "solid red 2px"
      self.tb_ln.focus()
      return
    else:
      self.lbl_submit.text = ""
      self.lbl_submit.visible = False
      self.tb_ln.border = ""
      
    if self.tb_ea.text == "" or not data_access.checkValidEmail(self.tb_ea.text):
      self.lbl_submit.text = "Invalid Email Address"
      self.lbl_submit.visible = True
      self.tb_ea.border = "solid red 2px"
      self.tb_ea.focus()
    else:
      self.lbl_submit.text = "Successfully Submitted"
      self.lbl_submit.icon = "fa:check"
      self.lbl_submit.foreground = "green"
      self.lbl_submit.visible = True
      self.tb_ea.border = ""
      self.btn_submit.visible = False
      now = datetime.now(timezone.utc)
      txtdate = now.strftime("%Y-%m-%d")
      txttime = now.strftime("%H:%M:%S")
      self.demo_user = {}
      self.demo_user["last_login_date"] = txtdate
      self.demo_user['last_login_time'] = txttime
      self.demo_user["user_fn"] = self.tb_fn.text
      self.demo_user["user_ln"] = self.tb_ln.text
      self.demo_user["user_ea"] = self.tb_ea.text
      self.demo_user["cc_id"] = self.btn_scan_cc_id.text
      # alert(self.demo_user)
      local_storage["demouser"] = self.demo_user
      time.sleep(3)
      self.setup_ven()


