import anvil.server
import anvil.google.auth, anvil.google.drive
from anvil.google.drive import app_files
import anvil.users
import anvil.tables as tables
import anvil.tables.query as q
from anvil.tables import app_tables
from anvil import alert
from anvil_extras.storage import local_storage
import re as re

__maintenance_mode = False   # False is normal setting
__offline_mode = True   # Default state of app is offline_mode = True (running local to the device with no Internet connection)

__regex_date = r"\d{4}\.\d\d\.\d\d"    # Regular expression for date format (example: 2023.03.15)
__app_g_version = False
__app_full_version = "2023.11.01"
__app_release_date = "2023.11.01"
__cache_format_date = "2023.11.01"

__home_form = None
__allow_exceptions = False   # If True, temporarily allow one or more expected Python exceptions to occur without user notification
__op_phases = [("Charcoal Production", 0), ("Charcoal Storage", 1), ("Biochar Activation", 2), ("Biochar Siting", 3)]
__logged_in_user = None   # This is set to a single row of the Anvil Users table
__current_user = { "first_name" : "(None)", "last_name" : "(None)", "email" : "(None)", "is_developer" : False, "is_restricted" : True }
__current_op = { "op_id" : "(None)", "op_name" : "(None)", "op_type_id" : "(None)", "op_type_desc" : "(None)", "data_collector_email" : "(None)", "data_collector_role" : "(None)" }
__demo_user = {}

__def_list = []
__current_card = -1
__ord = "1"
__ord_cmpt_1 = None
__ord_cmpt_2 = None
__ord_cmpt_3 = None

__CPC = None
__num1 = 0
__num2 = 0
__num3 = 0

def set_g_version(mode):
  global __app_g_version
  global __app_release_date
  global __app_full_version
  
  if mode:
    __app_g_version = True
    __app_release_date = "2023.11.04"
  else:
    __app_g_version = False
    __app_release_date = _app_full_version

def is_g_version():
  global __app_g_version

  return __app_g_version

def set_ord(x):
  global __ord

  __ord = x

def get_ord():
  global __ord

  return __ord

def set_ord_cmpt(ord, x):
  global __ord_cmpt_1
  global __ord_cmpt_2
  global __ord_cmpt_3
  
  if ord == "1":
    __ord_cmpt_1 = x
  elif ord == "2":
    __ord_cmpt_2 = x
  elif ord == "3":
    __ord_cmpt_3 = x

def get_ord_cmpt(ord):
  global __ord_cmpt_1
  global __ord_cmpt_2
  global __ord_cmpt_3
  
  if ord == "1":
    return __ord_cmpt_1
  elif ord == "2":
    return __ord_cmpt_2
  elif ord == "3":
    return __ord_cmpt_3
  else:
    return None

def get_op_phases():
  return __op_phases

def get_app_release_date():
  global __app_release_date

  return __app_release_date

def upgrade_cache(devcfdate):
  global __cache_format_date

  # If current cache format date is newer than devcfdate (the device's cache format date), then upgrade the device's cache and return True if successful or False if unsuccessful.
  if not re.search(__regex_date, devcfdate) or (devcfdate < __cache_format_date):
    # Insert code here to convert the device's cache format to the current (newer) cache format
    # return true if device cache format successfully upgraded; otherwise, return False
    return False
  else:
    # cache format matches that of latest version of app
    return True
  
def check_cache():
  global __app_release_date
  global __cache_format_date
  
  cfdate = local_storage.get('cacheformatdate')
  local_storage.store('appreldate', __app_release_date)
  local_storage.store('cacheformatdate', __cache_format_date)
  if cfdate:
    if (len(cfdate) == 10) and upgrade_cache(cfdate):
      return
    else:
      alert("App Update Will Clear Existing Cache")
    local_storage.clear()   # clear cache

def set_logged_in_user(user):
  global __logged_in_user

  __logged_in_user = user

def get_logged_in_user():
  global __logged_in_user

  return __logged_in_user

# def set_db_integrity_flag(db_integrity_flag):
#   global __db_integrity_flag
#   
#   __db_integrity_flag = db_integrity_flag
  
# def get_db_integrity_flag():
#   global __db_integrity_flag
#   
#   return __db_integrity_flag

def set_home_form(home_form):
  global __home_form

  __home_form = home_form

def get_home_form():
  global __home_form
  
  if __home_form is None:
    raise Exception("You must set the home form first.")
  return __home_form

def set_left_nav(op_title):
  hf = get_home_form()
  if op_title:
    hf.link_op.icon = "fa:folder-open"
    hf.link_op.text = op_title
    hf.dd_so.visible = True
    hf.dd_st.visible = True
  else:
    hf.link_op.icon = "fa:folder"
    hf.link_op.text = "Open Project"
    hf.dd_so.visible = False
    hf.dd_st.visible = False

# def get_login_email():
#     """If the app is offline then use the cached user email if one exists
#     If we're online then login with form and return the user email"""
#     # set_default_error_handling(error_handler)
#     alert("Get login")
#     try:
#       anvil.server.call('test_online')
#     except anvil.server.AppOfflineError:
#       alert("OFFLINE")
#       # use the cache
#       email = local_storage.get('email')
#       print(f'app is offline - using cached user email {email}')
#       if email is not None:
#         alert("OK Use")
#         return email
#       else:
#         alert("Unverified Use")
#         quit()
#     user = anvil.users.login_with_form()
#     while user is None:
#         user = anvil.users.login_with_form()
#     
#     email = user['email']
#     print(f'app is online for user - {email}')
#     return email

# def get_logged_in_user_email():
#   global __logged_in_user
# 
#   if __logged_in_user is None:
#     return "(None)"
#   else:
#     return __logged_in_user['email']

# def check_user():
#     """Check logged in user email matches the previously cached user email
#     if it doesn't then clear the cache"""
#      email = get_login_email()
#     email = get_logged_in_user_email()
#     cached_user = local_storage.get('user')
#     if cached_user is not None:    
#     remembered = local_storage.get('email', email)
#     if remembered != email:
#         # we have a different user clear their todos
#         local_storage.clear()
#     local_storage['email'] = email

def set_maintenance_mode(maintenance_mode):
  global __maintenance_mode

  __maintenance_mode = maintenance_mode

def is_maintenance_mode():
  global __maintenance_mode
  
  return __maintenance_mode

def logout_current_user():
  global __logged_in_user
  global __current_user
  global __current_op

  if not test_online_now():
    alert("Device Must Have Active Internet (Data) Connection To Log Out")
  else:
    verify = alert(content="Are you sure you want to log out?",
                   title="Preparing To Log Out",
                   large=True,
                   buttons=[
                       ("Yes", "YES"),
                       ("No", "NO")
                   ])
    if verify == "YES":
      local_storage.pop('user')
      local_storage.pop('operation')
      __logged_in_user = None   # This is set to a single row of the Anvil Users table
      __current_user = { "first_name" : "(None)", "last_name" : "(None)", "email" : "(None)", "is_developer" : False, "is_restricted" : True }
      __current_op = { "op_id" : "(None)", "op_name" : "(None)", "op_type_id" : "(None)", "op_type_desc" : "(None)", "data_collector_email" : "(None)", "data_collector_role" : "(None)" }
      anvil.users.logout()

def check_demo_user():
  global __demo_user
  
  if "demouser" in local_storage:
    __demo_user = local_storage["demouser"]
    # alert(__demo_user)
    return True
  else:
    # alert("none")
    return False

def get_demo_user_fn():
  global __demo_user

  if "user_fn" in __demo_user:
    return(__demo_user["user_fn"])
  else:
    return("(None)")

def get_demo_user_ln():
  global __demo_user

  if "user_ln" in __demo_user:
    return(__demo_user["user_ln"])
  else:
    return("(None)")

def get_demo_user_ea():
  global __demo_user

  if "user_ea" in __demo_user:
    return(__demo_user["user_ea"])
  else:
    return("(None)")

def get_demo_user_cc_id():
  global __demo_user

  if "cc_id" in __demo_user:
    return(__demo_user["cc_id"])
  else:
    return("(None)")

def set_cached_user(anvil_user):
  global __current_user
  
  if anvil_user is None:
    current_user = local_storage.get('user')
    if current_user is None:
      __current_user["first_name"] = "(None)"
      __current_user["last_name"] = "(None)"
      __current_user["email"] = "(None)"
      __current_user["is_developer"] = False
      __current_user["is_restricted"] = True
      return(False)
    else:
      __current_user = current_user
  else:
    __current_user["first_name"] = anvil_user['first_name']
    __current_user["last_name"] = anvil_user['last_name']
    __current_user["email"] = anvil_user['email']
    __current_user["is_developer"] = anvil_user['is_developer']
    __current_user["is_restricted"] = anvil_user['is_restricted']
    # if "user" in local_storage:
    #   local_storage.update("user", __current_user)
    # else:
    local_storage.store('user', __current_user)
    # print(f"Current User: {__current_user}")
  return(True)

def get_current_user_fn():
  global __current_user
  
  return(__current_user['first_name'])

def get_current_user_ln():
  global __current_user
  
  return(__current_user['last_name'])

def get_current_user_email():
  global __current_user
  
  return(__current_user['email'])

def is_current_user_developer():
  global __current_user
  
  return(__current_user['is_developer'])

def is_current_user_restricted():
  global __current_user
  
  return(__current_user['is_restricted'])

def set_cached_op(op_id, op_name, op_type_id, op_type_desc, data_collector_email, data_collector_role):
  global __current_op
  
  if op_id == "(None)":
    cached_op = local_storage.get('operation')
    if cached_op is None:
      __current_op["op_id"] = "(None)"
      __current_op["op_name"] = "(None)"
      __current_op["op_type_id"] = "(None)"
      __current_op["op_type_desc"] = "(None)"
      __current_op["data_collector_email"] = "(None)"
      __current_op["data_collector_role"] = "(None)"
      return(False)
    else:
      __current_op = cached_op
  else:
    __current_op["op_id"] = op_id
    __current_op["op_name"] = op_name
    __current_op["op_type_id"] = op_type_id
    __current_op["op_type_desc"] = op_type_desc
    __current_op["data_collector_email"] = data_collector_email
    __current_op["data_collector_role"] = data_collector_role
    local_storage.store('operation', __current_op)
    # print(__current_project)
  return(True)

def get_current_op_id():
  global __current_op

  return(__current_op['op_id'])

def get_current_op_name():
  global __current_op

  return(__current_op['op_name'])

def get_current_op_type_id():
  global __current_op

  return(__current_op['op_type_id'])

def get_current_op_type_desc():
  global __current_op

  return(__current_op['op_type_desc'])

def get_current_data_collector_email():
  global __current_op

  return(__current_op['data_collector_email'])

def get_current_data_collector_role():
  global __current_op

  return(__current_op['data_collector_role'])

def setNums(num1, num2, num3):
  global __num1
  global __num2
  global __num3

  __num1 = num1
  __num2 = num2
  __num3 = num3

def getNum1():
  global __num1

  return(__num1)

def getNum2():
  global __num2

  return(__num2)

def getNum3():
  global __num3

  return(__num3)

def UnHideMenu():
  x = getHomeForm()
  x.link_ds_0.visible = True
  x.link_ds_1.visible = True
  x.link_ds_2.visible = True
  x.link_ds_3.visible = True
  x.link_ds_4.visible = True
  x.link_ds_5.visible = True
  x.link_ds_6.visible = True
  x.link_ds_7.visible = True
  x.link_ds_8.visible = True
  x.link_ds_9.visible = True
  x.link_load_project.visible = False
  
def def_link_click(def_index):
    def_list = get_def()
    def_list[def_index].visible = True
    current_def_index = get_current_def_index()
    if current_def_index != def_index:
      def_list[current_def_index].visible = False
      set_current_def_index(def_index)

def set_cpc(x):
  global __CPC

  __CPC = x

def test_online_now():
  global __allow_exceptions
  
  try:
    __allow_exceptions = True
    anvil.server.call('test_online')
  except anvil.server.AppOfflineError:
    online_now = False
    alert("No Internet Connection (Heuristic Test)")
  else:
    online_now = True
    # alert("App is Online (All App Features Now Enabled)")
  finally:
    __allow_exceptions = False
  return online_now

# def set_online_now(online_now):
#   global __online_now
# 
#   __online_now = online_now
# 
# def is_online_now():
#   global __online_now
# 
#   return(__online_now)

def set_offline_mode(offline_mode):
  global __offline_mode

  __offline_mode = offline_mode

def is_offline_mode():
  global __offline_mode

  return __offline_mode

def setLauncherLinkLabel(ksn, ko):
  i = 0
  while i < 10 and not __def_list[i].visible:
    i += 1
  if i == 10:
    alert("Cannot set Launcher Link Label")
    return
  x = getHomeForm()
  if ksn == None:
    tksn = "(Unspecified)"
  else:
    tksn = ksn
  if ko == None:
    tko = "(Operator Unspecified)"
  else:
    tko = ko
  labl = f"Kiln {tksn} - {tko}"
  if i == 0:
    x.link_ds_0.text = labl
  elif i == 1:
    x.link_ds_1.text = labl
  elif i == 2:
    x.link_ds_2.text = labl
  elif i == 3:
    x.link_ds_3.text = labl
  elif i == 4:
    x.link_ds_4.text = labl
  elif i == 5:
    x.link_ds_5.text = labl
  elif i == 6:
    x.link_ds_6.text = labl
  elif i == 7:
    x.link_ds_7.text = labl
  elif i == 8:
    x.link_ds_8.text = labl
  elif i == 9:
    x.link_ds_9.text = labl

def set_def(def_list):
  global __def_list, __current_card

  __def_list = def_list
  __current_card = 0

def get_def():
  global __def_list

  return(__def_list)

def get_current_def_index():
  global __current_card
  
  return(__current_card)

def set_current_def_index(current_def_index):
  global __current_card
  
  __current_card = current_def_index

def error_handler(err):
  global __allow_exceptions
  
  # Display a friendly alert overlay rather than
  # the Anvil default red box when an error occurs.
  if not __allow_exceptions:
    alert(str(err), title="Error Notification")

def require_logged_in_online():
  global __logged_in_user
  
  if is_maintenance_mode():
    alert("Initialization And User Login Operations Are Disabled While App In Maintenance Mode")
    return False
  else:
    if is_offline_mode():
      conn = alert(content="Does This Device Currently Have A Stable Internet Connection Or Mobile Data Connection?",
                   title="Preparing To Go Online",
                   large=True,
                   buttons=[
                       ("Yes", "YES"),
                       ("No", "NO")
                   ])
      if not conn == "YES":
        alert("Login Is Possible Only With A Stable Internet Connection Or Mobile Data Connection")
        return False
  
  if test_online_now():
    set_offline_mode(False)
    if __logged_in_user == None:
      __logged_in_user = anvil.users.login_with_form(show_signup_option=False,allow_cancel=True)
    if set_cached_user(__logged_in_user) and (__logged_in_user is not None):
      return True
    else:
      alert("Login Unsuccessful")
      return False
  else:
    set_offline_mode(True)
    alert("Please Check Your Internet Connection Or Mobile Data Connection")
    return False