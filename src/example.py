def handler():
    token = load_token()
    return call_api(token)
