import os, requests

def render_create_header():

    headers = {
        "accept": "application/json",
        "authorization": f"Bearer {os.environ['RENDER_API_KEY']}"
    }

    return headers

def render_read_owners():

    url = "https://api.render.com/v1/owners?limit=20"
    headers = render_create_header()
    response = requests.get(url, headers=headers)
    
    return response.text

def render_get_env_var(group_id, env_name):
    '''
    https://api-docs.render.com/reference/retrieve-env-group-env-var
    '''

    url = f"https://api.render.com/v1/env-groups/{group_id}/env-vars/{env_name}"

    headers = {
        "accept": "application/json",
        "authorization": f"Bearer {os.environ['RENDER_API_KEY']}"
    }
    
    response = requests.get(url, headers=headers)

    return response

def render_create_update_env_var(env_group_id, env_var_name, env_var_value):
    '''
    https://api-docs.render.com/reference/update-env-group-env-var
    '''

    headers = render_create_header()
    url = f"https://api.render.com/v1/env-groups/{env_group_id}/env-vars/{env_var_name}"
    payload = { "value": env_var_value}
    response = requests.put(url, json=payload, headers=headers)

    if response.status_code == 200:
        data = response.json()
        print('successful')
    else:
        print(f"Request failed with status code: {response.status_code} {response.json()}")

def render_create_cron_job():
    '''
    https://api-docs.render.com/reference/create-service
    '''
    
    url = "https://api.render.com/v1/services"
    
    payload = {
        "type": "cron_job",
        "autoDeploy": "yes",
        "serviceDetails": {
            "previews": { "generation": "off" },
            "runtime": "python",
            "schedule": "25,55 * * * *",
            "envSpecificDetails": {
                "startCommand": "python script.py --env prod",
                "buildCommand": "pip install -r requirements.txt"
            },
            "plan": "pro_plus"
        },
        "name": "test",
        "ownerId": "tea",
        "repo": "https://github.com/a/b"
    }
    
    headers = {
        "accept": "application/json",
        "content-type": "application/json",
        "authorization": f"Bearer {os.environ['RENDER_API_KEY']}"
    }
    
    response = requests.post(url, json=payload, headers=headers)
    
    return response.text