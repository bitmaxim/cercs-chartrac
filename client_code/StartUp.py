# import anvil.server
# import anvil.facebook.auth
# import anvil.google.auth, anvil.google.drive
# from anvil.google.drive import app_files
# import anvil.users
# import anvil.tables as tables
# import anvil.tables.query as q
# from anvil.tables import app_tables

from anvil import open_form, alert, set_default_error_handling
import anvil.server
import anvil.users
from . import CTconfig
# from .Store import check_user


def offline_call(*args, **kws):
    raise anvil.server.AppOfflineError()

def mimic_offline_behaviour(mimic_offline):
    """mimic offline behaviour"""
    if not mimic_offline:
        return
    print('mimicing offline behaviour')
    anvil.server.is_app_online = lambda: False
    anvil.server.call = offline_call
    anvil.server.call_s = offline_call
    anvil.users.login_with_form = offline_call

if __name__ == "__main__":
    mimic_offline_behaviour(False) # set to True to mimic offline behaviour
    set_default_error_handling(CTconfig.error_handler)
    # launched_offline = not CTconfig.ct_is_app_online()
    # check_user()
    # open_form('App')
    # open_form('Launcher')
    # open_form('Offline')
    # open_form('DataEntryForm')
    # open_form('GPSComponent')
    open_form('HomeAnonComponent')
