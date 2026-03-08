# def validate_data(data, template):
#     for key, template_val in template.items():
#         assert key in data, Exception(f"mismatched key: {key}")
#         current_val = data[key]
#         if isinstance(template_val, dict):
#             assert isinstance(current_val, dict), Exception(f"bad type: {key}")
#             validate_data(current_val, template_val)
#         else:
#             assert type(current_val) == template_val, Exception(f"bad type: {key}")

# def get_key_path(current_path, key):
#     return f"{current_path}.{key}" if current_path else key


# def _validate_data(data, template, current_path=''):
#     mismatching_keys = data.keys() ^ template.keys()
#     assert not mismatching_keys, f"mismatched keys: {','.join([get_key_path(key, current_path) for key in mismatching_keys])}"
#     for key, template_val in template.items():
#         current_val = data[key]
#         key_path = get_key_path(key, current_path)
#         if isinstance(template_val, dict):
#             assert isinstance(current_val, dict), f"bad type: {key_path}"
#             _validate_data(current_val, template_val, key_path)
#         else:
#             assert type(current_val) == template_val, f"bad type: {key_path}"


# def validate_data(data, template):
#     try:
#         _validate_data(data, template)
#         return True, ''
#     except Exception as e:
#         return False, str(e)


def _validate_data(data, template, current_path=''):
    mismatching_keys = data.keys() ^ template.keys()
    assert not mismatching_keys, f"mismatched keys: {','.join([f'{current_path}.{key}' for key in mismatching_keys])}"
    for key, template_val in template.items():
        current_val = data[key]
        key_path = f"{current_path}.{key}"
        if isinstance(template_val, dict):
            assert isinstance(current_val, dict), f"bad type: {key_path}"
            _validate_data(current_val, template_val, key_path)
        else:
            assert type(current_val) == template_val, f"bad type: {key_path}"


def validate_data(data, template):
    try:
        _validate_data(data, template)
    except Exception as e:
        return False, str(e)
    else:
        return True, ''

template = {
    'user_id': int,
    'name': {
        'first': str,
        'last': str
    },
    'bio': {
        'dob': {
            'year': int,
            'month': int,
            'day': int
        },
        'birthplace': {
            'country': str,
            'city': str
        }
    }
}

john = {
    'user_id': 100,
    'name': {
        'first': 'John',
        'last': 'Cleese'
    },
    'bio': {
        'dob': {
            'year': 1939,
            'month': 11,
            'day': 27
        },
        'birthplace': {
            'country': 'United Kingdom',
            'city': 'Weston-super-Mare'
        }
    }
}

print(validate_data(john, template))
