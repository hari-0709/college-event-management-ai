import os
from dotenv import load_dotenv
from supabase import create_client
load_dotenv()
def get_supabase(token=None):
    client = create_client(os.environ['SUPABASE_URL'], os.environ['SUPABASE_KEY'])
    if token:
        client.postgrest.auth(token)
    return client
if __name__ == '__main__':
    get_supabase()
    print('Supabase client initialized')
