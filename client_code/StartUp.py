import anvil.server  
from anvil import open_form, alert, set_default_error_handling, get_url_hash
import CTconfig

if __name__ == "__main__":
  set_default_error_handling(CTconfig.error_handler)
  CTconfig.check_cache()
  approach = get_url_hash()
  if approach is not None and approach != "":
    if approach == "demo":
      CTconfig.set_demo_mode(True)
    else:
      alert(f"Unknown URL Hash: {approach}")
  else:
    open_form('HomeForm')
    # alert("System Update Operations Are Underway. Please Try Again Later.")