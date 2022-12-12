import anvil.server
import anvil.google.auth, anvil.google.drive
from anvil.google.drive import app_files
import anvil.users
import anvil.tables as tables
import anvil.tables.query as q
from anvil.tables import app_tables
from anvil import alert
from anvil_extras.storage import local_storage

__maintenance_mode = True
__offline_mode = True
__allow_excep = False
__current_user = { "first_name" : "", "last_name" : "", "email" : "", "is_developer" : False, "is_restricted" : True }

__def_list = []
__current_card = -1
__current_project = ""
__home_form = None
__CPC = None
__num1 = 0
__num2 = 0
__num3 = 0

def is_maintenance_mode():
  return(__maintenance_mode)

def set_cached_user(user):
  global __current_user
  
  if user is None:
    cached_user = local_storage.get('user')
    if cached_user is None:
      __current_user["first_name"] = ""
      __current_user["last_name"] = ""
      __current_user["email"] = ""
      __current_user["is_developer"] = False
      __current_user["is_restricted"] = True
      return(False)
    else:
      __current_user = cached_user
      return(True)
  else:
    __current_user["first_name"] = user['first_name']
    __current_user["last_name"] = user['last_name']
    __current_user["email"] = user['email']
    __current_user["is_developer"] = user['is_developer']
    __current_user["is_restricted"] = user['is_restricted']
    if "user" in local_storage:
      local_storage.update(("user", __current_user))
    else:
      local_storage.store('user', __current_user)
    return(True)

def get_current_user_fn():
  return(__current_user['first_name'])

def get_current_user_ln():
  return(__current_user['last_name'])

def get_current_user_email():
  return(__current_user['email'])

def is_current_user_developer():
  return(__current_user['is_developer'])

def is_current_user_restricted():
  return(__current_user['is_restricted'])

def setCurrentProject(x):
  global __current_project

  __current_project = x

def getCurrentProject():
  global __current_project

  return(__current_project)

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
  global __allow_excep
  global __online_now
  
  try:
    __allow_excep = True
    anvil.server.call('test_online')
  except anvil.server.AppOfflineError:
    __online_now = False
    # alert("No Internet Connection (Offline Data Collection Now Enabled)")
  else:
    __online_now = True
    # alert("App is Online (All App Features Now Enabled)")
  finally:
    __allow_excep = False
  return(__online_now)

def set_online_now(online_now):
  global __online_now

  __online_now = online_now

def is_online_now():
  global __online_now

  return(__online_now)

def set_offline_mode(offline_mode):
  global __offline_mode

  __offline_mode = offline_mode

def is_offline_mode():
  global __offline_mode

  return(__offline_mode)

def checkdac(x):
  return(x == dac_code)

def setHomeForm(x):
  global __home_form
  
  __home_form = x

def getHomeForm():
  global __home_form
  
  return(__home_form)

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
  
# This code displays a friendly alert overlay rather than
# the default red box when an error occurs.
def error_handler(err):
  global __allow_excep
  
  if not __allow_excep:
    alert(str(err), title="Error Notification")
  

  