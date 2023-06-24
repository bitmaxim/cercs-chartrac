from ._anvil_designer import StatusComponentTemplate
from anvil import *
import plotly.graph_objects as go
import anvil.server
import anvil.facebook.auth
import anvil.google.auth, anvil.google.drive
from anvil.google.drive import app_files
import anvil.users
import anvil.tables as tables
import anvil.tables.query as q
from anvil.tables import app_tables
# import CERCS_CharTrac.data_access
# import CERCS_CharTrac.navigat
from ..GPSComponent import GPSComponent
from .. import data_access
from .. import CTconfig
from .. import navigat
from .. import Store
from anvil_extras.storage import local_storage
from anvil_extras.storage import indexed_db


class StatusComponent(StatusComponentTemplate):
  def __init__(self, **properties):
    # Set Form properties and Data Bindings.
    self.init_components(**properties)

  def form_show(self, **event_args):
    # self.lb_project_loaded.visible = False
    # user = data_access.the_user()
    # navigat.go_qr_scan()
    if not CTconfig.show_demo_option():
      self.link_demo.visible = False

  def continue_show(self):
    cached_user_email = CTconfig.get_current_user_email()
    # if there is no cached user, then the device user must log in to select/initialize a project for offline data collection
    if cached_user_email == "(None)":
      if not CTconfig.require_logged_in_online():
        navigat.go_splash()
        return
      else:
        cached_user_email = CTconfig.get_current_user_email()
    # We know at this point that a cached user exists and the device is either offline or the currently cached user is logged in and the device is online
    op_cached = CTconfig.set_cached_op("(None)", "(None)", "(None)", "(None)", "(None)", "(None)")
    cached_op_dc_email = CTconfig.get_current_data_collector_email()
    # if op_cached is true, then check that the cached user is serving as the project's data collector
    if op_cached:
      if cached_user_email == cached_op_dc_email:
        # self.lb_dd_opname.visible = False
        # self.dd_opname.visible = False
        # self.lb_lb_opname.visible = True
        self.lb_opname.text = CTconfig.get_current_op_name()    # self.dd_projname.items[0][1]['Project']['ProjectTitle']
        # self.lb_opname.visible = True
        CTconfig.set_left_nav(self.lb_opname.text)
        self.lb_op_type.text = CTconfig.get_current_op_type_desc()
        self.lb_op_id.text = CTconfig.get_current_op_id()   # self.dd_projname.items[0][1]['Project']['ProjectType']['TypeDescription']
        fn = CTconfig.get_current_user_fn()
        ln = CTconfig.get_current_user_ln()
        if fn == "(None)" and ln == "(None)":
          self.lb_dc_name.text = fn
        else:
          self.lb_dc_name.text = fn + " " + ln
        self.lb_dc_email.text = cached_op_dc_email
        self.lb_dc_role.text = CTconfig.get_current_data_collector_role()    # self.dd_projname.items[0][1]['Role']['Role']
        self.toggle_activities(True, CTconfig.get_db_integrity_flag())
        return
      else:  # User must log in to upload cached data from another collector
        if cached_op_dc_email != "(None)":
          if not CTconfig.require_logged_in_online():
            s = "This device is locked until the cached data from " + cached_op_dc_email + " is uploaded to CERCS servers."
            alert(s)
            navigat.go_splash()
            return
          else: 
            alert("There may be a brief delay while cached data from another data collector using this device is uploaded.")
            Store.upload_cache()   # this also deletes cached item, operation
            op_cached = CTconfig.set_cached_op("(None)", "(None)", "(None)", "(None)", "(None)", "(None)")  # should return False
      
    if not CTconfig.require_logged_in_online():
      alert("User Must Login To Continue")
      navigat.go_splash()
      return
    else:
      cached_user_email = CTconfig.get_current_user_email()
      users_table_row = app_tables.users.get(email=cached_user_email)
      if users_table_row is None:
        s = "User [ " + cached_user_email + " ] Not Registered (Error 707)"
        alert(s)
        local_storage.pop('user')
        navigat.go_splash()
        return
      y = [(row['Operation']['OpTitle'], row) for row in app_tables.operationsusers.search(Email=users_table_row)]
      # SORT DD ITEMS BY PROJNAME
      y.sort()
      self.dd_opname.items = y
      opcount = len(self.dd_opname.items)
      if op_cached and opcount > 1:
        pn = CTconfig.get_current_op_name()
        # alert(pn)
        cached_op_in_user_list = False
        for i in range(opcount):
          if self.dd_opname.items[i][0] == pn:
            self.dd_opname.selected_value = self.dd_opname.items[i][1]
            cached_op_in_user_list = True
        if not cached_op_in_user_list:
          # This device potentially has cached data from a data collector of project pn that must be uploaded
          alert("There may be a brief delay while cached data from another data collector using this device is uploaded.")
          Store.upload_cache()
      # local_storage.store('ddprojnameitems', y)
      # self.plot_weight_history.visible = False
    # else:
    #   projcount = 1
    #  alert("You Must Log In To Initialize Your Project")
        # local_storage.clear()
     #  navigat.go_splash()
     # return
    # userprojs = app_tables.projectsusers.search(User_Email=uemail)
    # uplist = [r[]]
    # self.dd_projname.items = [(r['BiomassName'], r) for r in app_tables.projectsusers.search(tables.order_by('BiomassName'))]
    # Any code you write here will run when the form opens.
    
    # tmessage = "Number of dd items = " + str(projcount)
    # alert (tmessage)
    # h = CERCS_CharTrac.navigat.get_home_form()
    if opcount == 1:
      # self.label_1.visible = False
      self.lb_dd_opname.visible = False
      self.dd_opname.visible = False
      self.lb_lb_opname.visible = True
      if op_cached:
        pass
      else:
        self.lb_opname.text = self.dd_opname.items[0][1]['Operation']['OpTitle']
        self.lb_opname.visible = True
        self.lb_op_type_desc.text = self.dd_opname.items[0][1]['Operation']['OpType']['OpTypeDesc']
        self.lb_op_id.text = self.dd_opname.items[0][1]['Operation']['OpID']
      fn = CTconfig.get_current_user_fn()
      ln = CTconfig.get_current_user_ln()
      if fn == "(None)" and ln == "None":
        self.lbl_name.text = fn
      else:
        self.lbl_name.text = fn + " " + ln
      self.lbl_email.text = CTconfig.get_current_user_email()
      self.lbl_role.text = self.dd_opname.items[0][1]['Role']['Role']
      CTconfig.set_cached_op(self.lb_opname.text,
                                  self.dd_opname.items[0][1]['Operation']['OpType']['OpTypeID'],
                                  self.dd_opname.items[0][1]['Operation']['OpType']['OpTypeDesc'],
                                  self.dd_opname.items[0][1]['Role']['Role'])
      # CERCS_CharTrac.data_access.set_cur_user_project(self.dd_projname.items[0][1])
      measurements = []  # CERCS_CharTrac.data_access.my_measurements(self.dd_projname.selected_value['Project'])
      # self.lb_project_loaded.visible = True
      self.toggle_activities(True, self.dd_opname.items[0][1]['Operation']['OpDBIntegrityIssue'])
    else:
      if CTconfig.set_cached_op("(None)", "(None)", "(None)", "(None)", "(None)", "(None)"):
        pn = CTconfig.get_current_op_name()
        # alert(pn)
        for i in range(opcount):
          if self.dd_opname.items[i][0] == pn:
            self.dd_opname.selected_value = self.dd_opname.items[i][1]
        # self.dd_projname.selected_value = CTconfig.get_current_project_name()
        self.lb_op_type_desc.text = CTconfig.get_current_op_type_desc()
        fn = CTconfig.get_current_user_fn()
        ln = CTconfig.get_current_user_ln()
        if fn == "(None)" and ln == "None":
          self.lbl_name.text = fn
        else:
          self.lbl_name.text = fn + " " + ln
        self.lbl_email.text = CTconfig.get_current_user_email()
        self.lbl_role.text = CTconfig.get_current_op_user_role()
        measurements = []  # CERCS_CharTrac.data_access.my_measurements(self.dd_projname.selected_value['Project'])
        # self.lb_project_loaded.visible = True
        self.toggle_activities(True)
        # CTconfig.setCurrentProject(self.dd_projname.selected_value['Project']['ProjectTitle'])
      else:
        self.lb_op_type.text = "(None)"
        self.lbl_name.text = "(None)"
        self.lbl_email.text = "(None)"
        self.lbl_role.text = "(None)"
        measurements = []
        # self.lb_project_loaded.visible = False
        self.toggle_activities(False)
        # CTconfig.setCurrentProject("None")
      self.lb_dd_opname.visible = True
      self.dd_opname.visible = True
      self.lb_lb_opname.visible = False
      self.lb_opname.visible = False
      
    if len(measurements) > 0:
      for m in measurements:
        print("{} {} {}".format(m['RecordDate'], m['Cumulative'], m["RunWeight"]))
      # self.card_no_data.visible = False
      self.card_with_data.visible = True
      self.setup_graph()
      self.load_data()
    else:
      # self.card_no_data.visible = True
      self.card_with_data.visible = False
  
  def toggle_activities(self, turnon, db_integrity_flag):
    self.btn_resolve_data_issues.enabled = db_integrity_flag
    self.btn_resolve_data_issues.visible = db_integrity_flag
    self.btn_charcoal_production.enabled = turnon
    self.btn_charcoal_storage.enabled = turnon
    self.btn_biochar_activation.enabled = turnon
    self.btn_biochar_siting.enabled = turnon
    self.btn_register_asset.enabled = turnon
    self.btn_register_location.enabled = turnon
    self.btn_register_associate.enabled = turnon
    self.btn_register_biomass.enabled = turnon
    # self.btn_show_device_location.enabled = turnon

  def setup_graph(self):
    self.plot_weight_history.layout.title = 'Most Recent Kiln Production Cycles'
    
    self.plot_weight_history.layout.xaxis.title = 'Production Cycle'
    self.plot_weight_history.layout.xaxis.showgrid = True
    self.plot_weight_history.layout.xaxis.zeroline = True
    self.plot_weight_history.layout.xaxis.showline = True
    self.plot_weight_history.layout.xaxis.mirror = 'ticks'
    self.plot_weight_history.layout.xaxis.gridcolor = '#bdbdbd'
    self.plot_weight_history.layout.xaxis.gridwidth = 2
    self.plot_weight_history.layout.xaxis.zerolinecolor = '#969696'
    self.plot_weight_history.layout.xaxis.zerolinewidth = 4
    self.plot_weight_history.layout.xaxis.linecolor = '636363'
    self.plot_weight_history.layout.xaxis.linewidth = 6
    
    self.plot_weight_history.layout.yaxis.title = 'Single Cycle (kg) and Volume (L)'
    self.plot_weight_history.layout.yaxis.showgrid = True
    self.plot_weight_history.layout.yaxis.zeroline = True
    self.plot_weight_history.layout.yaxis.showline = True
    self.plot_weight_history.layout.yaxis.mirror = 'ticks'
    self.plot_weight_history.layout.yaxis.gridcolor = '#bdbdbd'
    self.plot_weight_history.layout.yaxis.gridwidth = 2
    self.plot_weight_history.layout.yaxis.zerolinecolor = '#969696'
    self.plot_weight_history.layout.yaxis.zerolinewidth = 4
    self.plot_weight_history.layout.yaxis.linecolor = '636363'
    self.plot_weight_history.layout.yaxis.linewidth = 6
    
  def load_data(self):
    measurements = CERCS_CharTrac.data_access.my_measurements(self.dd_projname.selected_value['Project'])
    if not measurements:
      return
    
    x = []
    h = []
    w = []
    for idx, m in enumerate(measurements):
      x.append(idx + 1)
      h.append(m['RunWeight'])
      w.append(m['Cumulative'])
      
    self.plot_weight_history.data = [
      go.Scatter(x = x, y = h, name='Single Cycle (kg)'),
      go.Bar(x = x, y = w, name="Volume (L)")
    ]

  # def button_add_measurement_click(self, **event_args):
  #   """This method is called when the button is clicked"""
  #   CERCS_CharTrac.navigat.go_add()

  def dd_opname_change(self, **event_args):
    # CTconfig.set_cur_user_project(self.dd_projname.selected_value)
    data_access.reset_measurements()
    # h = CERCS_CharTrac.navigat.get_home_form()
    if self.dd_opname.selected_value == None:
      # self.lb_dd_projname.visible = True
      # self.dd_projname.visible = True
      # self.lb_lb_projname.visible = False
      # self.lb_projname.visible = False
      self.lb_op_type_desc.text = "(None)"
      self.lbl_name.text = "(None)"
      self.lbl_email.text = "(None)"
      self.lbl_role.text = "(None)"
      # self.lb_project_loaded.visible = False
      self.toggle_activities(False)
      # self.card_no_data.visible = True
      # self.card_with_data.visible = False
      CTconfig.set_cached_op("(None)", "(None)", "(None)", "(None)", "(None)")
    else:
      # self.dd_projname.items[0][1]['Project']['ProjectType']['TypeDescription']
      # self.my_role.text = self.dd_projname.items[0][1]['Role']['Role']
      CTconfig.set_cached_op(self.dd_opname.selected_value['Operation']['OperationID'],
                                  self.dd_opname.selected_value['Operation']['OperationTitle'],
                                  self.dd_opname.selected_value['Operation']['OperationType']['TypeID'],
                                  self.dd_opname.selected_value['Operation']['OperationType']['TypeDescription'],
                                  self.dd_opname.selected_value['Role']['Role'] )
      self.lb_op_type_desc.text = CTconfig.get_current_op_type_desc()
      fn = CTconfig.get_current_user_fn()
      ln = CTconfig.get_current_user_ln()
      if fn == "(None)" and ln == "None":
        self.lbl_name.text = fn
      else:
         self.lbl_name.text = fn + " " + ln
      self.lbl_email.text = CTconfig.get_current_user_email()
      # THINK ABOUT HOW BEST TO SET ROLE VVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVV
      self.lbl_role.text = CTconfig.get_current_data_collector_role()
      # CTconfig.setCurrentProject(self.dd_projname.selected_value['Project']['ProjectTitle'])
      self.toggle_activities(True)
      # self.lb_project_loaded.visible = True
      measurements = []  # CERCS_CharTrac.data_access.my_measurements(self.dd_projname.selected_value['Project'])
      # if len(measurements) > 0:
      #   for m in measurements:
      #     print("{} {} {}".format(m['RecordDate'], m['Cumulative'], m["RunWeight"]))
        # self.card_no_data.visible = False
      #   self.card_with_data.visible = True
      #   self.setup_graph()
      #   self.load_data()
      # else:
        # self.card_no_data.visible = True
       #  self.card_with_data.visible = False

  def btn_resolve_data_issues_click(self, **event_args):
    navigat.go_resolve_data_issues()

  def link_sml_click(self, **event_args):
    if self.link_sml.role == "selected":
      self.link_sml.text = " SHOW MY LOCATION"
      self.link_sml.role = "default"
      self.gps.remove_from_parent()
    else:
      self.link_sml.text = " CLOSE MY LOCATION"
      self.link_sml.role = "selected"
      self.gps = GPSComponent()
      self.add_component(self.gps)

  def link_ecd_click(self, **event_args):
    result = alert(content = "WARNING: THIS DELETES ALL CERCS CHARTRAC DATA ON THIS DEVICE - PROCEED WITH DELETION?", title="", large=True, buttons=[("Yes",True), ("No",False)])
    if result:
      local_storage.clear()
      indexed_db.clear()

  def link_create_user_account_click(self, **event_args):
    """This method is called when the link is clicked"""
    pass

  def link_sml_copy_2_click(self, **event_args):
    """This method is called when the link is clicked"""
    pass

  def btn_cc_click(self, **event_args):
    navigat.go_charcoal_collection()

  def btn_register_hh_click(self, **event_args):
    navigat.go_register_hh()

  def link_demo_click(self, **event_args):
    """This method is called when the link is clicked"""
    # alert("Demonstration Mode Available Soon")
    home_form = CTconfig.get_home_form()
    home_form.link_status.visible = False
    home_form.link_login_logout.visible = False
    navigat.go_demo_login()







 