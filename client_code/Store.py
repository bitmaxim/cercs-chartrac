import anvil.users
import anvil.server
from anvil import *
from anvil_extras.storage import local_storage
from datetime import datetime, timezone
from . import CTconfig

__d_user_project_role = {}  # "Project Title" : "<project title>" 
__d_biomass = {}  # <biomass name> : <select frequency>
__d_locations = {}
__d_kilns = {}  # <kiln id> : <kiln type>
__d_kiln_operators = {}
__d_data_collectors = {}


def set_online_now_status(online_now):
  global __online_now
  __online_now = __online_now
  
def update_todos(todos):
    call_or_queue_save(todos)

def get_todos(cached=False):
    if cached:
        return local_storage.get('todos', [])
    try:
        todos = anvil.server.call_s('get_todos')
        local_storage['todos'] = todos
        return todos
    except anvil.server.AppOfflineError:
        return local_storage.get('todos', [])


def call_or_queue_save(to_save):
    """save todos in the server or store in local_storage['unsaved']"""
    # try:
    #     anvil.server.call_s('save', to_save)
    # except anvil.server.AppOfflineError:
    #     print('app is offline - storing unsaved changes')
    local_storage['unsaved'] = {"when": datetime.now().astimezone().isoformat(), "to_save": to_save}
    # finally:
    local_storage['todos'] = to_save

def check_unsaved():
    """this function is called in the App's form show event
    if we have unsaved changes attempt to save these on the server
    """
    unsaved = local_storage.get('unsaved')
    if unsaved is None:
        print('nothing unsaved')
        return
    elif not anvil.server.is_app_online():
        print('unsaved changes but still offline')
        return
    else:
        print('attempting to save unsaved changes')
        del local_storage['unsaved']

    last_saved = anvil.server.call_s('get_last_update')
    when = datetime.fromisoformat(unsaved['when'])

    if when > last_saved:
        # we haven't updated since they were last offline
        print('commiting unsaved changes')
        call_or_queue_save(unsaved['to_save'])
    else:
        # we've updated since the last offline call so consider this cache stale
        print('cache is stale - removing unsaved changes')

# This code displays an Anvil alert, rather than
# the default red box, when an error occurs.

# def error_handler(err):
#   alert(str(err), title="An error has occurred")


def get_login_email():
    """If the app is offline then use the cached user email if one exists
    If we're online then login with form and return the user email"""
    # set_default_error_handling(error_handler)
    alert("Get login")
    try:
      anvil.server.call('test_online')
    except anvil.server.AppOfflineError:
      alert("OFFLINE")
      # use the cache
      email = local_storage.get('email')
      print(f'app is offline - using cached user email {email}')
      if email is not None:
        alert("OK Use")
        return email
      else:
        alert("Unverified Use")
        quit()
    user = anvil.users.login_with_form()
    while user is None:
        user = anvil.users.login_with_form()
    
    email = user['email']
    print(f'app is online for user - {email}')
    return email


def check_user():
    """Check our user email matches the previously cached user email
    if it doesn't then clear the cache"""
    email = get_login_email()
    alert("returned")
    remembered = local_storage.get('email', email)
    if remembered != email:
        # we have a different user clear their todos
        local_storage.clear()
    local_storage['email'] = email
