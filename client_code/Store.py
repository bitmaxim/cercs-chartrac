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

def upload_cache():
  # only upload and delete complete records of current cached operation; leave incomplete data records on the device
  # incomplete records might exist if during a production cycle the device was borrowed and used by a data collector not associated with the originally cached project
  # delete cached key, operation
  local_storage.pop('operation')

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

