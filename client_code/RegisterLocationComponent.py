from ._anvil_designer import RegisterLocationComponentTemplate
from anvil import *
import anvil.server
# import anvil.facebook.auth
import anvil.google.auth, anvil.google.drive
from anvil.google.drive import app_files
import anvil.users
import anvil.tables as tables
import anvil.tables.query as q
from anvil.tables import app_tables
# import CERCS_CharTrac.navigat
# import CERCS_CharTrac.data_access
from datetime import date, datetime, timezone
import anvil.image
# import CERCS_CharTrac.CTconfig

class RegisterLocationComponent(RegisterLocationComponentTemplate):
  def __init__(self, **properties):
    # Set Form properties and Data Bindings.
    self.init_components(**properties)
    
    # Any code you write here will run when the form opens.
    # self.curr_user.text = anvil.server.call('get_curr_user')
    # if CERCS_CharTrac.data_access.get_cur_user_project() == None:
    #   self.card_1.visible = False
    # else:
    # self.card_no_project.visible = False
    #   self.dd_locations.items = [(row['ShortName'], row) for row in app_tables.locationsregistered.search(tables.order_by('ShortName'), Project=CERCS_CharTrac.data_access.get_cur_user_project()['Project'])]
    #   self.dd_sos.items = self.dd_locations.items
    #   self.btn_select_action_cancel.visible = False   # DELETE THIS TEMP FIX
    self.cb_freezegps.checked = False
    self.latsave = ""
    self.lonsave = ""
    self.namephoto1 = ""
    self.namephoto2 = ""
    self.image_1.source = None
    self.image_2.source = None
    self.dd_loc_type.items = [(row['LocationType'], row) for row in app_tables.locationtypes.search(tables.order_by('LocationType'))]
    t = CERCS_CharTrac.CTconfig.get_current_project_name()
    p = app_tables.projects.search(ProjectTitle=t)
    pp = p[0]
    self.dd_op_loc.items = [(row['ShortName'], row) for row in app_tables.locationsregistered.search(tables.order_by('ShortName'), Project=pp)]

  def rb_action_reset(self):
    self.dd_loc_type.visible = False
    self.lb_no_reg_loc.visible = False
    self.btn_select_action_cancel.visible = True
    self.rb_register_new_loc.selected = False
    self.rb_register_new_loc.enabled = True
    self.rb_view_edit_loc.selected = False
    self.rb_view_edit_loc.enabled = True
    self.rb_delete_loc.selected = False
    self.rb_delete_loc.enabled = True

  def rb_action_lock(self):
    self.dd_loc_type.visible = True
    self.lb_no_reg_loc.visible = False
    self.btn_select_action_cancel.visible = not self.rb_register_new_loc.selected
    self.rb_register_new_loc.enabled = self.rb_register_new_loc.selected
    self.rb_view_edit_loc.enabled = self.rb_view_edit_loc.selected
    self.rb_delete_loc.enabled = self.rb_delete_loc.selected

  def toggle_dd_loc(self, show_dd):
    if show_dd:
      if len(self.dd_op_loc.items) == 0:
        self.lb_no_reg_loc.visible = True
      else:
        self.rb_action_lock()
        self.dd_op_loc.selected_value = None
        self.dd_op_loc.visible = True
    else:
      self.lb_no_reg_loc.visible = False
      self.dd_op_loc.visible = False

  def toggle_gp_loc_name_desc(self, show_gp, name_editable, desc_editable):
    if show_gp:
      self.tb_loc_shortname.enabled = True
      if name_editable:
        self.tb_loc_shortname.text = ""
      self.tb_loc_desc.enabled = True
      if desc_editable:
        self.tb_loc_desc.text = ""
      self.lb_rnl.visible = False
      self.lb_rnl.text = ""
    self.tb_loc_shortname.enabled = name_editable
    self.tb_loc_desc.enabled = desc_editable
    self.gp_loc_name_desc.visible = show_gp

  def toggle_gp_more_reg_new_loc(self, show_gp, at_location):
    
    self.gp_more_reg_new_loc.visible = show_gp
  
  
  def use_device_gps(self):
    result = alert(content = "Are you physically present at this location now?", title="", large=True, buttons=[("Yes",True), ("No",False)])
    if result:
       result = alert(content="Is this app currently running on a gps-enabled mobile device such as a smartphone or tablet?",
               title="Users of GPS-Enabled Mobile Devices",
               large=True,
               buttons=[
                 ("Yes", True),
                 ("No", False)
               ])
    else:
      result = False
    print(f"The user chose {result}")
    return(result)
    
  def geolocator_1_update_location (self, lat, lng, **event_args):
    # This method is called when the user's location is updated
    if self.cb_freezegps.checked:
      return
    now = datetime.now(timezone.utc)
    
    self.lb_logged_date.text = now.strftime("%Y-%m-%d")
    self.lb_logged_time.text = now.strftime("%H:%M:%S")
    self.tb_latitude.text = lat
    self.tb_longitude.text = lng
    

  # def lat_change(self, **event_args):
  #   self.geolocator_1_update_location(self.lat.text,self.lng.text)
  
  # def lng_change(self, **event_args):
  #   self.geolocator_1_update_location(self.lat.text,self.lng.text)
    
  # def geolocator_1_update_location(self, **event_args):
  #   """This method is called when the user's location is updated"""
  #   pass

  def rb_register_new_loc_clicked(self, **event_args):
    self.rb_action_lock()
    self.toggle_gp_loc_name_desc(True, True, True)
    self.gp_buttons.visible = True

  def rb_view_edit_loc_clicked(self, **event_args):
    self.toggle_dd_loc(True)

  def rb_delete_loc_clicked(self, **event_args):
    self.toggle_dd_loc(True)

  def btn_select_action_cancel_click(self, **event_args):
    if self.rb_register_new_loc.selected or self.rb_view_edit_loc.selected or self.rb_delete_loc.selected:
      self.dd_op_loc.visible = False
      self.rb_action_reset()
      self.toggle_gp_loc_name_desc(False, True, True)
      self.gp_buttons.visible = False
    else:
      CERCS_CharTrac.navigat.go_status()()

  def rb_gps_yes_clicked(self, **event_args):
    self.toggle_gps_question(False)
    if self.rb_view_edit_loc.selected == True:
      self.dd_locations.visible = False
      self.tb_loc_shortname.text = self.dd_locations.selected_value['ShortName']
      self.tb_loc_desc.text = self.dd_locations.selected_value['Description']
   
    self.btn_select_action_cancel.visible = False
    self.cb_freezegps.checked = False
    self.cb_freezegps.visible = True
    self.lb_latitude.visible = True
    if len(self.latsave) > 0:
      self.tb_latitude.text = self.latsave
    self.tb_latitude.visible = True
    self.lb_longitude.visible = True
    if len(self.lonsave) > 0:
      self.tb_longitude.text = self.lonsave
    self.tb_longitude.visible = True
    self.lb_ld.visible = True
    self.lb_logged_date.visible = True
    self.lb_lt.visible = True
    self.lb_logged_time.visible = True
    self.lb_reg_date_time.visible = True
    self.dp_reg_date_time.date = datetime.now(timezone.utc)  # date.today()
    self.dp_reg_date_time.visible = True
    self.gp_reg_new_loc.visible = True
    # self.lb_loc_short_name.visible = True
    # self.tb_loc_shortname.visible = True
    # self.lb_loc_description.visible = True
    # self.tb_loc_desc.visible = True
    self.file_loader_1.visible = True
    self.file_loader_2.visible = True
    self.image_1.visible = True
    self.image_2.visible = True
    self.btn_submit.visible = True
    self.btn_cancel_submit.visible = True

  

  def btn_submit_click(self, **event_args):
    if self.rb_delete_loc.selected == True:
      # delete row from table
      if self.dd_locations.selected_value is not None:
        self.dd_locations.selected_value.delete()
        self.dd_locations.items = [(row['ShortName'], row) for row in app_tables.locationsregistered.search(tables.order_by('ShortName'), Project=CERCS_CharTrac.data_access.get_cur_user_project()['Project'])]
        # self.dd_locations.items = [(row['ShortName'], row) for row in app_tables.locationsregistered.search(tables.order_by('ShortName'))]
      self.btn_continue.visible = False
      self.btn_continue_cancel.visible = False
      self.btn_select_action_cancel.visible = True
      self.lb_q_physically_there.visible = False
      self.rb_gps_yes.selected = False
      self.rb_gps_yes.visible = False
      self.rb_gps_no.selected = False
      self.rb_gps_no.visible = False
      self.dd_locations.visible = False
      
      self.gp_reg_new_loc.visible = False
      # self.lb_loc_short_name.visible = False
      # self.tb_loc_shortname.visible = False
      self.tb_loc_shortname.enabled = True
      # self.lb_loc_description.visible = False
      # self.tb_loc_desc.visible = False
      self.tb_loc_desc.enabled = True
      
      self.lb_latitude.visible = False
      self.lb_longitude.visible = False
      
      self.tb_latitude.visible = False
      self.tb_latitude.enabled = True
      
      self.tb_longitude.visible = False
      self.tb_longitude.enabled = True
      self.lb_regdatelabel.visible = False
      
      self.lb_regdate.visible = False
      self.btn_submit.visible = False
      self.btn_cancel_submit.visible = False
      self.lb_q_physically_there.visible = False
      self.rb_gps_yes.selected = False
      self.rb_gps_yes.visible = False
      self.rb_gps_no.selected = False
      self.rb_gps_no.visible = False
      self.rb_register_new_loc.selected = False
      self.rb_register_new_loc.enabled = True
      self.rb_view_edit_loc.selected = False
      self.rb_view_edit_loc.enabled = True
      self.rb_delete_loc.selected = False
      self.rb_delete_loc.enabled = True
      return
    if len(self.tb_latitude.text) < 1:
      self.lb_error_msg.text = "Latitude Required (Enter 0 If Unknown or Not Currently Determinable)"
      self.lb_error_msg.visible = True
    elif len (self.tb_longitude.text) < 1:
      self.lb_error_msg.text = "Longitude Required (Enter 0 If Unknown or Not Currently Determinable)"
      self.lb_error_msg.visible = True
    elif len(self.tb_loc_shortname.text) < 1:
      self.lb_error_msg.text = "Short Name Required"
      self.lb_error_msg.visible = True
    elif len(self.tb_loc_desc.text) < 1:
      self.lb_error_msg.text = "Description Required"
      self.lb_error_msg.visible = True
    else:
      # try:
      #   self.weight = int(self.text_box_weight.text)
      #   self.rate = int(self.text_box_rate.text)
      #   self.date = self.date_of_measurement.date
      # except TypeError as te:
      #  return "Invalid Format: Could Not Convert Data."
      # except Exception as x:
      # return "Unknown Error {}".format(x)self.lb_error_msg.visible = False
      if self.rb_register_new_loc.selected == True:
        error = CERCS_CharTrac.data_access.add_location("KO", CERCS_CharTrac.data_access.get_cur_user_project()['Project'], self.tb_loc_shortname.text, self.tb_loc_desc.text, self.tb_latitude.text, self.tb_longitude.text, self.lb_logged_date.text, self.image_1.source, self.image_2.source, self.namephoto1, self.namephoto2)
        if error:
          self.lb_error_msg.text = error
          self.lb_error_msg.visible = True
        else:
          CERCS_CharTrac.navigat.go_home()
      else:
        # View/Edit Selected
        self.dd_locations.selected_value['ShortName'] = self.tb_loc_shortname.text
        self.dd_locations.selected_value['Description'] = self.tb_loc_desc.text
        self.dd_locations.selected_value['Latitude'] = self.tb_latitude.text
        self.dd_locations.selected_value['Longitude'] = self.tb_longitude.text
        # Update Date
        # Update Photo1
        # Update Photo1 Filename
        # Update Photo2
        # Update Photo2 Filename
        self.btn_continue.visible = False
        self.btn_continue_cancel.visible = False
        self.btn_select_action_cancel.visible = True
        self.lb_q_physically_there.visible = False
        self.rb_gps_yes.selected = False
        self.rb_gps_yes.visible = False
        self.rb_gps_no.selected = False
        self.rb_gps_no.visible = False
        self.dd_locations.visible = False
      
        self.lb_loc_short_name.visible = False
        self.tb_loc_shortname.visible = False
        self.tb_loc_shortname.enabled = True
        self.lb_loc_description.visible = False
      
        self.tb_loc_desc.visible = False
        self.tb_loc_desc.enabled = True
        self.lb_latitude.visible = False
        self.lb_longitude.visible = False
      
        self.tb_latitude.visible = False
        self.tb_latitude.enabled = True
      
        self.tb_longitude.visible = False
        self.tb_longitude.enabled = True
        self.lb_regdatelabel.visible = False
      
        self.lb_regdate.visible = False
        self.btn_submit.visible = False
        self.btn_cancel_submit.visible = False
        self.lb_q_physically_there.visible = False
        self.rb_gps_yes.selected = False
        self.rb_gps_yes.visible = False
        self.rb_gps_no.selected = False
        self.rb_gps_no.visible = False
        self.rb_register_new_loc.selected = False
        self.rb_register_new_loc.enabled = True
        self.rb_view_edit_loc.selected = False
        self.rb_view_edit_loc.enabled = True
        self.rb_delete_loc.selected = False
        self.rb_delete_loc.enabled = True
        self.cb_freezegps.visible = False
        self.lb_reg_date_time.visible = False
        self.lb_regdatelabel.visible = False
        self.dp_reg_date_time.visible = False
        self.lb_regdate.visible = False
        self.lb_logged_date.visible = False
        self.lb_logged_time.visible = False
        self.lb_ld.visible = False
        self.lb_lt.visible = False
        self.file_loader_1.visible = False
        self.file_loader_2.visible = False
        self.image_1.visible = False
        self.image_2.visible = False
        
  def rb_gps_no_clicked(self, **event_args):
    if self.rb_view_edit_loc.selected == True:
      self.lb_q_physically_there.visible = False
      self.rb_gps_yes.selected = False
      self.rb_gps_yes.visible = False
      self.rb_gps_no.selected = False
      self.rb_gps_no.visible = False
      self.dd_locations.visible = False
      self.gp_reg_new_loc.visible = True
      # self.lb_loc_short_name.visible = True
      self.tb_loc_shortname.text = self.dd_locations.selected_value['ShortName']
      # self.tb_loc_shortname.visible = True
      # self.lb_loc_description.visible = True
      self.tb_loc_desc.text = self.dd_locations.selected_value['Description']
      # self.tb_loc_desc.visible = True
      self.lb_latitude.visible = True
      self.tb_latitude.text = self.dd_locations.selected_value['Latitude']
      self.tb_latitude.visible = True
      self.lb_longitude.visible = True
      self.tb_longitude.text = self.dd_locations.selected_value['Longitude']
      self.tb_longitude.visible = True
      self.lb_regdatelabel.visible = True
      self.lb_regdate.text = self.dd_locations.selected_value['DateRegistered']
      self.lb_regdate.visible = True
      # Display Images
      self.btn_select_action_cancel.visible = False
      self.btn_submit.visible = True
      self.btn_cancel_submit.visible = True
    else:
      self.lb_latitude.visible = True
      # self.tb_latitude.text = self.dd_locations.selected_value['Latitude']
      self.tb_latitude.visible = True
      self.lb_longitude.visible = True
      # self.tb_longitude.text = self.dd_locations.selected_value['Longitude']
      self.tb_longitude.visible = True
      self.rb_register_new_loc.enabled = self.rb_register_new_loc.selected
      self.rb_view_edit_loc.enabled = self.rb_view_edit_loc.selected
      self.rb_delete_loc.enabled = self.rb_delete_loc.selected
      self.btn_select_action_cancel.visible = False
      self.cb_freezegps.checked = True
      self.cb_freezegps.visible = False
      self.lb_latitude.visible = True
      self.latsave = self.tb_latitude.text
      self.tb_latitude.text = ""
      self.tb_latitude.visible = True
      self.lb_longitude.visible = True
      self.lonsave = self.tb_longitude.text
      self.tb_longitude.text = ""
      self.tb_longitude.visible = True
      self.lb_reg_date_time.visible = True
      self.dp_reg_date_time.date = datetime.now(timezone.utc)  # date.today()
      self.dp_reg_date_time.visible = True
      self.lb_ld.visible = False
      self.lb_logged_date.visible = False
      self.lb_lt.visible = False
      self.lb_logged_time.visible = False
      self.lb_loc_short_name.visible = True
      self.tb_loc_shortname.visible = True
      self.lb_loc_description.visible = True
      self.tb_loc_desc.visible = True
      self.file_loader_1.visible = True
      self.file_loader_2.visible = True
      self.image_1.visible = True
      self.image_2.visible = True
      self.btn_submit.visible = True
      self.btn_cancel_submit.visible = True
    
  
  def dd_locations_change(self, **event_args):
    if self.rb_view_edit_loc.selected == True:
      if self.dd_locations.selected_value == None:
        # Placeholder Selected
        self.lb_q_physically_there.visible = False
        self.rb_gps_yes.selected = False
        self.rb_gps_yes.visible = False
        self.rb_gps_no.selected = False
        self.rb_gps_no.visible = False
        self.btn_continue.visible = False
        self.btn_continue_cancel.visible = False
        # self.lb_latitude.visible = False
        # self.tb_latitude.visible = False
        # self.lb_longitude.visible = False
        # self.tb_longitude.visible = False
        self.btn_select_action_cancel.visible = True
      else:
        result = self.use_device_gps()
        self.gp_buttons.visible = False
        self.btn_select_action_cancel.visible = True
    else: # must be delete location option
      if self.dd_locations.selected_value == None:
        # Placeholder Selected
        pass
        # self.toggle_gps_question(False)
        # self.btn_continue.visible = False
        # self.btn_continue_cancel.visible = False
        # self.btn_select_action_cancel.visible = True
      else:
        self.dd_locations.visible = False
        self.btn_select_action_cancel.visible = False
        # self.remove_gps_question()
        self.gp_reg_new_loc.visible = True
        self.tb_loc_shortname.text = self.dd_locations.selected_value['ShortName']
        self.tb_loc_shortname.enabled = False
        self.tb_loc_desc.text = self.dd_locations.selected_value['Description']
        self.tb_loc_desc.enabled = False
        self.btn_continue.visible = False
        self.btn_continue_cancel.visible = False
        
        self.gp_more_reg_new_loc.visible = True
        self.lb_latitude.visible = True
        self.lb_longitude.visible = True
        self.tb_latitude.text = self.dd_locations.selected_value['Latitude']
        self.tb_latitude.visible = True
        self.tb_latitude.enabled = False
        self.tb_longitude.text = self.dd_locations.selected_value['Longitude']
        self.tb_longitude.visible = True
        self.tb_longitude.enabled = False
        self.lb_regdatelabel.visible = True
        self.lb_regdate.text = self.dd_locations.selected_value['DateRegistered']
        self.lb_regdate.visible = True
        self.btn_submit.visible = True
        self.btn_cancel_submit.visible = True
        
  def file_loader_1_change(self, file, **event_args):
    """This method is called when a new file is loaded into this FileLoader"""
    small_img = anvil.image.generate_thumbnail(self.file_loader_1.file, 800)
    self.image_1.source = small_img
    self.namephoto1 = self.file_loader_1.file.name

  def file_loader_2_change(self, file, **event_args):
    """This method is called when a new file is loaded into this FileLoader"""
    small_img = anvil.image.generate_thumbnail(self.file_loader_2.file, 800)
    self.image_2.source = small_img
    self.namephoto2 = self.file_loader_2.file.name

  def btn_cancel_submit_click(self, **event_args):
    self.rb_action_reset()
    self.toggle_gp_loc_name_desc(False, True, True)
    
    self.lb_error_msg.visible = False
    # self.toggle_gps_question(False)
    
    self.cb_freezegps.checked = False
    # self.cb_freezegps.visible = False
    # self.lb_latitude.visible = False
    # if len(self.latsave) > 0:
    #   self.tb_latitude.text = self.latsave
    self.tb_latitude.text = ""
    # self.tb_latitude.visible = False
    # self.lb_longitude.visible = False
    # if len(self.lonsave) > 0:
    #   self.tb_longitude.text = self.lonsave
    self.tb_longitude.text = ""
    # self.tb_longitude.visible = False
    # self.lb_ld.visible = False
    self.lb_logged_date.visible = False
    self.lb_lt.visible = False
    self.lb_logged_time.visible = False
    self.lb_reg_date_time.visible = False
    self.dp_reg_date_time.visible = False
    self.gp_more_reg_new_loc.visible = False
    # self.lb_loc_short_name.visible = False
    # self.tb_loc_shortname.visible = False
    # self.lb_loc_description.visible = False
    # self.tb_loc_desc.visible = False
    self.file_loader_1.clear()
    self.file_loader_1.visible = False
    self.file_loader_2.clear()
    self.file_loader_2.visible = False
    self.image_1.source = None
    self.image_1.visible = False
    self.image_2.source = None
    self.image_2.visible = False
    self.btn_submit.visible = False
    self.btn_cancel_submit.visible = False
    
    self.lb_regdatelabel.visible = False
    self.lb_regdate.visible = False

  def btn_continue_click(self, **event_args):
    if len(self.tb_loc_shortname.text) < 1:
      self.lb_rnl.text = "Location Name Required"
      self.lb_rnl.visible = True
      return
    elif len(self.tb_loc_desc.text) < 1:
      self.lb_rnl.text = "Description Required"
      self.lb_rnl.visible = True
    else:
      # CHECK EXISTENCE OF SHORT NAME IN DB
      lnpr = app_tables.locationsregistered.get(ShortName=self.tb_loc_shortname.text)
      if lnpr != None:
        self.lb_rnl.text = "Location Name Previously Registered"
        self.lb_rnl.visible = True
      else:
        # Lock the location name (prevent it from being edited)
        self.tb_loc_shortname.enabled = False
        
        self.lb_rnl.text = ""
        self.lb_rnl.visible = False
        self.gp_buttons.visible = False
        manual_gps = not self.use_device_gps()
        if not manual_gps:
          # self.toggle_gps_question(False)
          if self.rb_view_edit_loc.selected == True:
            self.dd_locations.visible = False
            self.tb_loc_shortname.text = self.dd_locations.selected_value['ShortName']
            self.tb_loc_desc.text = self.dd_locations.selected_value['Description']
   
          self.btn_select_action_cancel.visible = False
          self.cb_freezegps.checked = False
          self.cb_freezegps.visible = True
          self.lb_latitude.visible = True
          if len(self.latsave) > 0:
            self.tb_latitude.text = self.latsave
          self.tb_latitude.visible = True
          self.lb_longitude.visible = True
          if len(self.lonsave) > 0:
            self.tb_longitude.text = self.lonsave
          self.tb_longitude.visible = True
          self.lb_ld.visible = True
          self.lb_logged_date.visible = True
          self.lb_lt.visible = True
          self.lb_logged_time.visible = True
          self.lb_reg_date_time.visible = True
          self.dp_reg_date_time.date = datetime.now(timezone.utc)  # date.today()
          self.dp_reg_date_time.visible = True
          
          # self.lb_loc_short_name.visible = True
          # self.tb_loc_shortname.visible = True
          # self.lb_loc_description.visible = True
          # self.tb_loc_desc.visible = True
          self.file_loader_1.visible = True
          self.file_loader_2.visible = True
          self.image_1.visible = True
          self.image_2.visible = True
          self.gp_more_reg_new_loc.visible = True
          self.btn_submit.visible = True
          self.btn_cancel_submit.visible = True
          self.btn_select_action_cancel.visible = False
        else:
          if self.rb_view_edit_loc.selected == True:
            self.lb_q_physically_there.visible = False
            self.rb_gps_yes.selected = False
            self.rb_gps_yes.visible = False
            self.rb_gps_no.selected = False
            self.rb_gps_no.visible = False
            self.dd_locations.visible = False
            self.gp_reg_new_loc.visible = True
            # self.lb_loc_short_name.visible = True
            self.tb_loc_shortname.text = self.dd_locations.selected_value['ShortName']
            # self.tb_loc_shortname.visible = True
            # self.lb_loc_description.visible = True
            self.tb_loc_desc.text = self.dd_locations.selected_value['Description']
            # self.tb_loc_desc.visible = True
            self.lb_latitude.visible = True
            self.tb_latitude.text = self.dd_locations.selected_value['Latitude']
            self.tb_latitude.visible = True
            self.lb_longitude.visible = True
            self.tb_longitude.text = self.dd_locations.selected_value['Longitude']
            self.tb_longitude.visible = True
            self.lb_regdatelabel.visible = True
            self.lb_regdate.text = self.dd_locations.selected_value['DateRegistered']
            self.lb_regdate.visible = True
            # Display Images
            self.btn_select_action_cancel.visible = False
            self.btn_submit.visible = True
            self.btn_cancel_submit.visible = True
          else:
            self.lb_latitude.visible = True
            # self.tb_latitude.text = self.dd_locations.selected_value['Latitude']
            self.tb_latitude.visible = True
            self.lb_longitude.visible = True
            # self.tb_longitude.text = self.dd_locations.selected_value['Longitude']
            self.tb_longitude.visible = True
            self.rb_register_new_loc.enabled = self.rb_register_new_loc.selected
            self.rb_view_edit_loc.enabled = self.rb_view_edit_loc.selected
            self.rb_delete_loc.enabled = self.rb_delete_loc.selected
            self.btn_select_action_cancel.visible = False
            self.cb_freezegps.checked = True
            self.cb_freezegps.visible = False
            self.lb_latitude.visible = True
            self.latsave = self.tb_latitude.text
            self.tb_latitude.text = ""
            self.tb_latitude.visible = True
            self.lb_longitude.visible = True
            self.lonsave = self.tb_longitude.text
            self.tb_longitude.text = ""
            self.tb_longitude.visible = True
            self.lb_reg_date_time.visible = True
            self.dp_reg_date_time.date = datetime.now(timezone.utc)  # date.today()
            self.dp_reg_date_time.visible = True
            self.lb_ld.visible = False
            self.lb_logged_date.visible = False
            self.lb_lt.visible = False
            self.lb_logged_time.visible = False
            self.lb_loc_short_name.visible = True
            self.tb_loc_shortname.visible = True
            self.lb_loc_description.visible = True
            self.tb_loc_desc.visible = True
            self.file_loader_1.visible = True
            self.file_loader_2.visible = True
            self.image_1.visible = True
            self.image_2.visible = True
            self.btn_submit.visible = True
            self.btn_cancel_submit.visible = True
            self.gp_more_reg_new_loc.visible = True
    

  def btn_continue_cancel_click(self, **event_args):
    self.toggle_gp_loc_name_desc(False, True, True)
    self.gp_buttons.visible = False
    self.rb_action_reset()

  def btn_return_to_home_click(self, **event_args):
    CERCS_CharTrac.navigat.go_home()


  def dd_sos_change(self, **event_args):
    if self.dd_sos.selected_value == None:
      self.cp_esn.visible = False
      self.dd_sd1.selected_value = self.dd_sd1.items[0]
      self.dd_sd2.selected_value = self.dd_sd2.items[0]
      self.dd_sd3.selected_value = self.dd_sd3.items[0]
      self.dd_sd4.selected_value = self.dd_sd4.items[0]
    else:
      self.cp_esn.visible = True 

  def button_1_click(self, **event_args):
    digits = f"{self.dd_sd1.selected_value}{self.dd_sd2.selected_value}{self.dd_sd3.selected_value}{self.dd_sd4.selected_value}"
    if digits == "0000":
      alert("Error: 0000 is invalid as a stake number")
    else:
      self.gp_more_reg_new_loc.visible = True

  def button_2_click(self, **event_args):
    operations_site = self.dd_sos.selected_value['ShortName']
    digits = f"{self.dd_sd1.selected_value}{self.dd_sd2.selected_value}{self.dd_sd3.selected_value}{self.dd_sd4.selected_value}"
    if digits == "0000":
      alert("Error: 0000 is invalid as a stake number")
    else:
      msg = f"Operations Site: {operations_site}\nStake Number: {digits}\nLatitude: {self.tb_latitude.text}\nLongitude: {self.tb_longitude.text}\nDate: {self.lb_logged_date.text} (UTC)\nTime: {self.lb_logged_time.text} (UTC)\n\nIs This Correct?"
      c = confirm(msg)
      if c:
        # alert("Submitting Data")
        errorcode = CERCS_CharTrac.data_access.add_pile(self.dd_sos.selected_value, digits, self.tb_latitude.text, self.tb_longitude.text, self.lb_logged_date.text, self.lb_logged_time.text)
        if errorcode:
          alert("Error Code 37")
        else:
          alert("Success")
        CERCS_CharTrac.navigat.go_load_project()

  def button_3_click(self, **event_args):
    CERCS_CharTrac.navigat.go_load_project()

  def dd_loc_type_change(self, **event_args):
    self.dd_op_loc.visible = True
    # self.dd_op_loc.items = FILTER locations according to type

  def dd_op_loc_change(self, **event_args):
    self.dd_cp.visible = True
    # self.dd_cp.items = FILTER charcoal piles by loc(ation)





      









