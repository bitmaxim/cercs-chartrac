from ._anvil_designer import CharcoalCollectionComponentTemplate
from anvil import *
import anvil.server
import anvil.facebook.auth
import anvil.google.auth, anvil.google.drive
from anvil.google.drive import app_files
import anvil.users
import anvil.tables as tables
import anvil.tables.query as q
from .. import data_access
from anvil.tables import app_tables
from datetime import datetime, timezone
from .. import CTconfig
from ..QRScannerComponent import QRScannerComponent
from anvil_extras.storage import local_storage
from anvil_extras.storage import indexed_db
import re as re

# create_store() is a classmethod that takes a store_name
# it will create another store object inside the browsers IndexedDB
# or return the store object if it already exists
# the cc_store acts as dictionary like object
cc_store = indexed_db.create_store('ccdata')

class CharcoalCollectionComponent(CharcoalCollectionComponentTemplate):
  save_fn = ""
  save_cc = "Daniel Velásquez"
  
  save_lat = ""
  save_lon = ""
  save_date = ""
  save_time = ""
  def __init__(self, **properties):
    # Set Form properties and Data Bindings.
    self.init_components(**properties)

    x = CTconfig.check_demo_user()
    self.save_cc = CTconfig.get_demo_user_fn() + " " + CTconfig.get_demo_user_ln() + " (" + CTconfig.get_demo_user_ea() + ") [" + CTconfig.get_demo_user_cc_id() +"]"
    # alert(self.save_cc)
    ord = CTconfig.get_ord()
    # if ord in local_storage:
    #   cs_id = local_storage[ord]
    cs_id = "A000"
    self.load_saved_data(cs_id)
    # else:
    home_form = CTconfig.get_home_form()
    if ord == "1":
      self.lb_on.text = home_form.link_ds_0.text
      self.lb_cs_id.text = "CU90707"
      if "ul1" in local_storage:
        self.dd_bft.visible = False
        self.btn_check.visible = True
        self.btn_check.enabled = False
    elif ord == "2":
      self.lb_on.text = home_form.link_ds_1.text
      self.lb_cs_id.text = "CU90709"
      if "ul2" in local_storage:
        self.dd_bft.visible = False
        self.btn_check.visible = True
        self.btn_check.enabled = False
    elif ord == "3":
      self.lb_on.text = home_form.link_ds_2.text
      self.lb_cs_id.text = "CU90713"
      if "ul3" in local_storage:
        self.dd_bft.visible = False
        self.btn_check.visible = True
        self.btn_check.enabled = False
    # self.dd_bft.selected_value = "Coconut Shell Pieces"
    CTconfig.set_ord_cmpt(ord, self)
    if ord != "1":
      self.card_1.visible = False
    
    # self.repeating_panel_1.items = app_tables.signatures.search()
    # Any code you write here will run when the form opens.
    # self.me_marker = None
    # home_form = CTconfig.get_home_form()
    # alert(home_form.idt)
    # if home_form.idt == "6":
    #   pass
    # elif home_form.idt == "13":
    #   self.lb_cc_name.text = "Leonie Hawkins"


  def geolocator_1_update_location (self, lat, lng, **event_args):
    # This method is called when the user's location is updated
    now = datetime.now(timezone.utc)
    # now = datetime.datetime.now()
    if self.btn_upload.enabled:
      return
    # self.curr_user.text = anvil.server.call('get_curr_user')
    self.logged_date.text = now.strftime("%Y-%m-%d")
    self.logged_time.text = now.strftime("%H:%M:%S")
    self.lat.text = lat
    self.lng.text = lng


  def lat_change(self, **event_args):
    self.geolocator_1_update_location(self.lat.text,self.lng.text)

  def lng_change(self, **event_args):
    self.geolocator_1_update_location(self.lat.text,self.lng.text)

  def btn_savesig_click(self, **event_args):
    """This method is called when the button is clicked"""
    line1 = self.tb_dc.text + "," + self.tb_route_hh.text + "," + self.tb_op_name.text + "," + self.tb_cs_id.text
    line2 = self.dd_bft.selected_value + "," + str(self.tb_charcoal_weight.text) + "," + str(self.tb_payment.text)
    line3 = " "
    anvil.server.call('add_char', line1, line2, line3)
    # self.signature_capture_1.clear()
    self.tb_route_hh.text = "R73 / H388"
    self.tb_op_name.text = "Laila Bibi"
    self.tb_cs_id.text = ""
    self.tb_charcoal_weight.text = "0"
    self.tb_payment.text = "0"
    # self.name_box.text = ""
    self.repeating_panel_1.items = app_tables.signatures.search()

  def btn_clearsig_click(self, **event_args):
    self.signature_capture_1.clear()

  # def tb_hh_id_focus(self, **event_args):
  #   self.tb_hh_id.text = self.q_rscanner_component_1.rcode

  # def tb_cs_id_focus(self, **event_args):
  #   self.tb_cs_id.text = self.q_rscanner_component_1.rcode

  def tb_op_id_focus(self, **event_args):
    self.tb_op_id.text = self.q_rscanner_component_1.rcode

  def tb_charcoal_weight_change(self, **event_args):
    """This method is called when the text in this text box is edited"""
    self.tb_payment.text = str(float(self.tb_charcoal_weight.text) * 9)

  def btn_upload_click(self, **event_args):
    """This method is called when the button is clicked"""
    data_access.add_ven("RT / HH", self.save_lat, self.save_lon, self.save_cc, self.lb_on.text, self.lb_cs_id.text, self.dd_bft.selected_value, self.tb_cw.text, self.image_1.source, self.save_fn, self.save_date, self.save_time)
    ord = CTconfig.get_ord()
    if ord == "1":
      del local_storage['date1']
      del local_storage['time1']
      del local_storage['lat1']
      del local_storage['lon1']
      del local_storage['bft1']
      del local_storage['cw1']
      del cc_store['pic1']
      local_storage['ul1'] = "True"
    elif ord == "2":
      del local_storage['date2']
      del local_storage['time2']
      del local_storage['lat2']
      del local_storage['lon2']
      del local_storage['bft2']
      del local_storage['cw2']
      del cc_store['pic2']
      local_storage['ul2'] = "True"
    elif ord == "3":
      del local_storage['date3']
      del local_storage['time3']
      del local_storage['lat3']
      del local_storage['lon3']
      del local_storage['bft3']
      del local_storage['cw3']
      del cc_store['pic3']
      local_storage['ul3'] = "True"
    self.btn_upload.enabled = False
    self.dd_bft.visible = False 
    self.tb_cw.visible = False
    self.file_loader_1.visible = False
    self.image_1.visible = False
    self.btn_upload.visible = False
    self.btn_check.enabled = False
    self.btn_check.visible = True 
    self.btn_upload.visible = False
  
  def btn_collect_click(self, **event_args):
    """This method is called when the button is clicked"""
    # self.dd_rt_hh.enabled = False
    # self.dd_dc.enabled = False
    # self.tb_cs_id.enabled = False
    self.dd_bft.enabled = False
    self.save_date = self.logged_date.text
    self.save_time = self.logged_time.text
    self.save_lat = self.lat.text
    self.save_lon = self.lng.text
    ord = CTconfig.get_ord()
    if ord == "1":
      local_storage['date1'] = self.save_date
      local_storage['time1'] = self.save_time
      local_storage['lat1'] = self.save_lat
      local_storage['lon1'] = self.save_lon
    elif ord == "2":
      local_storage['date2'] = self.save_date
      local_storage['time2'] = self.save_time
      local_storage['lat2'] = self.save_lat
      local_storage['lon2'] = self.save_lon
    elif ord == "3":
      local_storage['date3'] = self.save_date
      local_storage['time3'] = self.save_time
      local_storage['lat3'] = self.save_lat
      local_storage['lon3'] = self.save_lon
    self.tb_cw.enabled = False
    self.file_loader_1.enabled = False
    self.log_date.visible = True 
    self.log_time.visible = True 
    self.logged_date.visible = True 
    self.logged_time.visible = True 
    self.btn_collect.enabled = False
    self.btn_upload.enabled = True 

  def file_loader_1_change(self, file, **event_args):
    """This method is called when a new file is loaded into this FileLoader"""
    if file:
      self.save_fn = file.name
      trimmed_img = anvil.image.generate_thumbnail(file, 800)
      self.image_1.visible = True
      self.image_1.source = trimmed_img
      ord = CTconfig.get_ord()
      if ord  == "1":
        cc_store['pic1'] = trimmed_img.get_bytes()
      elif ord == "2":
        cc_store['pic2'] = trimmed_img.get_bytes()
      elif ord == "3":
        cc_store['pic3'] = trimmed_img.get_bytes()
      self.btn_collect_click()
      # self.item['ImageName'] = fn
      # self.item['Image'] = trimmed_img
    # s = f"The file's name is: {file.name}"
    # local_storage['jss'] = s
    # alert(s)
    # print(f"{local_storage['jss']}")
    # indexed_db['pic'] = file.get_bytes()
    # print(f"The number of bytes in the file is: {file.length}")
    # print(f"The file's content type is: {file.content_type}")
    # print(f"The file's contents are: '{file.get_bytes()}'")
    # self.image_1.source = self.file_loader_1.file

  def load_saved_data(self, cs_id):
    # if cs_id in cc_store:
    #   x = cc_store[cs_id]
    #   if x["opname"] != "(None)":
    #     self.dd_on.selected_value = x["opname"]
    #   if x["bft"] != "(None)":
    #     self.dd_bft.selected_value = x["bft"]
    #   if x["weight"] != "(None)":
    #     self.tb_cw.text = x["weight"]
    #   if x["lat"] != "(None)":
    #     self.save_lat = x["lat"]
    #   if x["lon"] != "(None)":
    #     self.save_lon = x["lon"]
    #   if x["date"] != "(None)":
    #     self.save_date = x["date"]
    #   if x["time"] != "(None)":
    #     self.save_date = x["date"]
    ord = CTconfig.get_ord()
    if ord == "1":
      if "date1" in local_storage:
        self.save_date = local_storage['date1']
        self.btn_collect.enabled = False
        self.btn_upload.enabled = True
      if "time1" in local_storage:
        self.save_time = local_storage['time1']
      if "lat1" in local_storage:
        self.save_lat = local_storage['lat1']
      if "lon1" in local_storage:
        self.save_lon = local_storage['lon1']
      if "bft1" in local_storage:
        self.dd_bft.selected_value = local_storage['bft1']
        self.tb_cw.visible = True
      if "cw1" in local_storage:
        self.tb_cw.text = local_storage['cw1']
        self.file_loader_1.visible = True
        self.image_1.visible = True
      if "pic1" in cc_store:
        file_contents = cc_store['pic1']
        pic_media = anvil.BlobMedia(content_type="image/jpg", content=file_contents, name="pic1.jpg")
        self.image_1.source = pic_media
        # self.image_1.visible = True
    elif ord == "2":
      if "date2" in local_storage:
        self.save_date = local_storage['date2']
        self.btn_collect.enabled = False
        self.btn_upload.enabled = True
      if "time2" in local_storage:
        self.save_time = local_storage['time2']
      if "lat2" in local_storage:
        self.save_lat = local_storage['lat2']
      if "lon2" in local_storage:
        self.save_lon = local_storage['lon2']
      if "bft2" in local_storage:
        self.dd_bft.selected_value = local_storage['bft2']
        self.tb_cw.visible = True
      if "cw2" in local_storage:
        self.tb_cw.text = local_storage['cw2']
        self.file_loader_1.visible = True
        self.image_1.visible = True
      if "pic2" in cc_store:
        file_contents = cc_store['pic2']
        pic_media = anvil.BlobMedia(content_type="image/jpg", content=file_contents, name="pic2.jpg")
        self.image_1.source = pic_media
    elif ord == "3":
      if "date3" in local_storage:
        self.save_date = local_storage['date3']
        self.btn_collect.enabled = False
        self.btn_upload.enabled = True
      if "time3" in local_storage:
        self.save_time = local_storage['time3']
      if "lat3" in local_storage:
        self.save_lat = local_storage['lat3']
      if "lon3" in local_storage:
        self.save_lon = local_storage['lon3']
      if "bft3" in local_storage:
        self.dd_bft.selected_value = local_storage['bft3']
        self.tb_cw.visible = True
      if "cw3" in local_storage:
        self.tb_cw.text = local_storage['cw3']
        self.file_loader_1.visible = True
        self.image_1.visible = True
      if "pic3" in cc_store:
        file_contents = cc_store['pic3']
        pic_media = anvil.BlobMedia(content_type="image/jpg", content=file_contents, name="pic3.jpg")
        self.image_1.source = pic_media
    
      
  def tb_cs_id_change(self, **event_args):
    """This method is called when the text in this text box is edited"""
    pass

  def tb_cs_id_lost_focus(self, **event_args):
    """This method is called when the TextBox loses focus"""
    pass

  def tb_cs_id_pressed_enter(self, **event_args):
    """This method is called when the user presses Enter in this text box"""
    pass

  def dd_bft_change(self, **event_args):
    ord = CTconfig.get_ord()
    if ord == "1":
      local_storage['bft1'] = self.dd_bft.selected_value
    elif ord == "2":
      local_storage['bft2'] = self.dd_bft.selected_value
    elif ord == "3":
      local_storage['bft3'] = self.dd_bft.selected_value
    self.tb_cw.visible = True
  
  
  def tb_cw_pressed_enter(self, **event_args):
    ord = CTconfig.get_ord()
    # alert("Weight Box Pressed Enter; Storing for Ord = {ord} Weight = {self.tb_cw.text}")
    if ord == "1":
      local_storage['cw1'] = self.tb_cw.text
    elif ord == "2":
      local_storage['cw2'] = self.tb_cw.text
    elif ord == "3":
      local_storage['cw3'] = self.tb_cw.text
    self.file_loader_1.visible = True 
    self.image_1.visible = True 

  def tb_cw_focus(self, **event_args):
    """This method is called when the TextBox gets focus"""
    self.btn_check.visible = True 

  def btn_check_click(self, **event_args):
    ord = CTconfig.get_ord()
    # alert("Weight Box Lost Focus; Storing for Ord = {ord} Weight = {self.tb_cw.text}")
    if ord == "1":
      local_storage['cw1'] = self.tb_cw.text
    elif ord == "2":
      local_storage['cw2'] = self.tb_cw.text
    elif ord == "3":
      local_storage['cw3'] = self.tb_cw.text
    self.file_loader_1.visible = True 
    self.image_1.visible = True 
      









