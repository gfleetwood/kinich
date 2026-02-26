def health_check(id):

    headers = {'X-Api-Key': '{}'.format(os.environ['HEALTHCHECKS_API_KEY'])}
    response = requests.get('https://healthchecks.io/api/v3/checks/{}/pings/'.format(id), headers = headers)

    df = (
        pd.DataFrame(response.json()['pings'])
        [['date', 'type']]
        .sort_values(['date'], ascending = False)
    )

    df