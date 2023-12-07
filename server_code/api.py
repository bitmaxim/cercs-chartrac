import anvil.files
from anvil.files import data_files
import anvil.email
import anvil.secrets
import anvil.users
import anvil.tables as tables
import anvil.tables.query as q
from anvil.tables import app_tables
import anvil.server
import uuid

@anvil.server.http_endpoint('/authorize')
def authorize():
  data = anvil.server.request.body_json
  if not data:
    return anvil.server.HttpResponse(400, 'You must submit a JSON body via POST')
  # Get user name and password
  email = data.get('email')
  password = data.get('password')
  if not email or not password:
    return anvil.server.HttpResponse(400, 'Email and password are required')
  
  try:
    user = anvil.users.login_with_email(email, password)
    if not user:
      return anvil.server.HttpResponse(403, 'Invalid login.')
  except anvil.users.AuthenticationFailed:
      return anvil.server.HttpResponse(403, 'Invalid login.')
  # Return user's API key
  if not user['api_key']:
    user['api_key'] = str(uuid.uuid4())
    
  return {'api_key' : user['api_key']}

@anvil.server.http_endpoint('/add_measurement')
def add_measurement():
  # Expect an API key
  pass

@anvil.server.http_endpoint('/hello/:name')
def hello(name, **query_params):
  return {
    'message': 'Hello {} from the API'.format(name),
    'body': anvil.server.request.body_json,
    'query': query_params
  }