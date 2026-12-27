def obfuscator(func):
    def wrapper():
        data = func()
        name = data['name']
        if len(name) > 2:
            name = name[0] + '*' * (len(name) - 2) + name[-1]
        data['name'] = name
        data['password'] = '*' * len(data['password'])
        return data

    return wrapper


@obfuscator
def get_credentials():
    return {
        'name': 'StasBasov',
        'password': 'iamthebest'
    }


print(get_credentials())
