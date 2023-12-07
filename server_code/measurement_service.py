import anvil.files
from anvil.files import data_files
import anvil.email
import anvil.secrets
import datetime
import anvil.facebook.auth
import anvil.google.auth, anvil.google.drive, anvil.google.mail
from anvil.google.drive import app_files
import anvil.users
import anvil.tables as tables
import anvil.tables.query as q
from anvil.tables import app_tables
import anvil.server

@anvil.server.callable
def get_cached_user_row(cached_user_email):
  return app_tables.users.get(email=cached_user_email)

@anvil.server.callable
def my_measurements(project):
  # user = anvil.users.get_user()
  if not project:
    return []
  measurements = app_tables.measurements.search(tables.order_by("RecordDate", ascending=True), Project=project)
  return measurements

@anvil.server.callable
def add_measurement(record_date, weight_in_pounds, run_weight, x):
  created_date = datetime.datetime.now()
  user = get_user()
  if not user:
    raise Exception("You must log in to call this method.")
  app_tables.measurements.add_row(CreatedDate=created_date,
                                  
                                  RunWeight=run_weight,
                                  Cumulative=weight_in_pounds, FinalVal=x, User=None)
  return True

@anvil.server.callable
def add_ven(rt_hh, lat, lon, dc, opname, csid, bft, cw, img, imgfn, dt, tm):
  app_tables.vendata.add_row(RouteHH=rt_hh, Latitude=lat, Longitude=lon,  DataCollector=dc, OperatorName=opname, CookstoveID=csid, BiomassFuelType=bft, Weight=cw, Image=img, ImageFN=imgfn, DateCC=dt, TimeCC=tm)
  return True

@anvil.server.callable
def add_location(loctype, project, locshortname, locdesc, loclat, loclon, regdate, photo1, photo2, namephoto1, namephoto2):
  # created_date = datetime.datetime.now()
  user = anvil.users.get_user()
  if not user:
    raise Exception("You must log in to call this method.")
  app_tables.locationsregistered.add_row(# CreatedDate=created_date,
                                  LocationType=loctype,
                                  Project=project,
                                  ShortName=locshortname,
                                  Description=locdesc,
                                  Latitude=loclat,
                                  Longitude=loclon,
                                  DateRegistered=regdate,
                                  RegisteringUser=user,
                                  Photo1=photo1,Photo2=photo2, NamePhoto1=namephoto1, NamePhoto2=namephoto2)
  return True

@anvil.server.callable
def add_pile(sos, digits, latitude, longitude, logged_date, logged_time):
  app_tables.piles.add_row(OpLocation=sos, StakeDigits=digits, Latitude=latitude, Longitude=longitude, DateString=logged_date, TimeString=logged_time)
  return True

@anvil.server.callable
def add_associate(fn, ln, uid, adddate):
  user = anvil.users.get_user()
  if not user:
    raise Exception("You must log in to call this method.")
  app_tables.associatesregistered.add_row(AssociateID=uid, FirstName=fn, LastName=ln, DateRegistered=adddate, RegisteringUser=user)
  return True

@anvil.server.callable
def get_user():
  user = anvil.users.get_user()
  return user

@anvil.server.callable
def get_curr_user():
  user = anvil.users.get_user()
  return user['email']

@anvil.server.callable
def check_unlock_mm(s):
  return s == "700"

@anvil.server.callable
def my_projects(my_email):
  myprojres = app_tables.projectsusers.search(User_Email=my_email)
  myproj = []
  for proj in myprojres:
    myproj.append(proj['Project']['ProjectName'])
  # De-Duplicate Project Names
  myproj = list(dict.fromkeys(myproj))
  return myproj.sort()

@anvil.server.callable
def my_roles (my_email, project_id):
  pass

@anvil.server.callable
def test_online():
  # do nothing
  pass