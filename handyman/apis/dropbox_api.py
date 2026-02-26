'''
https://github.com/donaldm314/dropbox-commandline-oauth-refresh/blob/main/oauth2-with-refresh.py

dbx.files_upload(img_bytes, fname)
dbx.files_upload(b"Potential headline: Game 5 a nail-biter as Warriors inch out Cavs", '/story.txt')
dbx.files_upload(pickle.dumps(d), '/test2/story.python')

metadata, response = dbx.files_download('/test2/story.python')
contents = response.content
pickle.loads(contents)

link = dbx.sharing_create_shared_link_with_settings("/test/podcast_rss.xml").url
'''

def dbx_auth():

    import dropbox
    from dropbox import DropboxOAuth2FlowNoRedirect

    '''
    This example walks through a basic oauth flow using the existing long-lived token type
    Populate your app key and app secret in order to run this locally
    '''

    APP_KEY = ""
    APP_SECRET = ""
    auth_flow = DropboxOAuth2FlowNoRedirect(APP_KEY, APP_SECRET, token_access_type="offline")

    authorize_url = auth_flow.start()
    print("1. Go to: " + authorize_url)
    print("2. Click \"Allow\" (you might have to log in first).")
    print("3. Copy the authorization code.")
    auth_code = input("Enter the authorization code here: ").strip()

    try:
        oauth_result = auth_flow.finish(auth_code)
    except Exception as e:
        print('Error: %s' % (e,))
        exit(1)

    with dropbox.Dropbox(oauth2_access_token=oauth_result.access_token) as dbx:
        dbx.users_get_current_account()
        print("Successfully set up client!")

    print(oauth_result.access_token, oauth_result.refresh_token)

def dbx_create_client_with_token():
    
    endpoint = 'https://api.dropbox.com/oauth2/token?grant_type=refresh_token&refresh_token={}&client_id={}&client_secret={}'.format(
        refresh_token, client_id, client_secret
    )

    access_token = requests.post(endpoint).json()['access_token']
    dbx = dropbox.Dropbox(access_token)

    return dbx_con

def dbx_create_client_with_token2():

    code = 'l9F'
    client_id = 'eri'
    client_secret  = 'xc0'

    a = 'https://api.dropbox.com/oauth2/token?code={}&grant_type=authorization_code&client_id={}&client_secret={}'.format(
        code, client_id, client_secret
    )

    res = requests.post(a)
    access_token = res.json()['access_token']
    refresh_token = res.json()['refresh_token']

    dbx = dropbox.Dropbox(access_token)

    return dbx_con

def dbx_create_client():
    
    #dbx = dropbox.Dropbox(os.environ['DBOX_API_KEY'])

    dbx = dropbox.Dropbox(
        app_key=os.environ['DBX_CLIENT_ID'],
        app_secret=os.environ['DBX_CLIENT_SECRET'],
        oauth2_refresh_token=os.environ['DBX_REFRESH_TOKEN'],
    )

    return dbx

def dbx_read_files(client, folder):

    files = client.files_list_folder("folder")

    results = [
       client.files_download(entry.path_lower)
       for entry in files.entries
       if (isinstance(entry, dropbox.files.FileMetadata))
    ]

    return results

def dbx_rename_or_move_file(client, old_file_path: str, new_file_path: str) -> bool:

  client.files_move(
    img_metadata.path_display,
    img_metadata.path_display.replace(old_file_path, new_file_path)
  )
  
  return True

def dbx_get_img_info(dbx, entry):

    img_info = dbx.files_download(entry.path_lower)
    img_to_process_metadata = img_info[0]
    img_to_process_bytes = img_info[1].content
    img_to_process_pil = Image.open(BytesIO(img_to_process_bytes))
    img_to_process_np = np.asanyarray(img_to_process_pil)
    result = (img_to_process_np, img_to_process_metadata.name)

    return result