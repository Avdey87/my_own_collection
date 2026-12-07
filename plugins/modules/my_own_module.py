#!/usr/bin/python
# -*- coding: utf-8 -*-

DOCUMENTATION = r'''
---
module: my_own_module
short_description: Creates a text file with specific content
description:
    - This module creates a text file at a specified path with specified content.
options:
    path:
        description: Path to the file to create.
        required: true
        type: str
    content:
        description: Content to write into the file.
        required: true
        type: str
'''

EXAMPLES = r'''
- name: Create a test file
  my_own_module:
    path: /tmp/test.txt
    content: "Hello, Netology!"
'''

RETURN = r'''
message:
    description: Result message.
    type: str
    returned: always
    sample: 'File created successfully'
'''

import os
from ansible.module_utils.basic import AnsibleModule

def run_module():
    module_args = dict(
        path=dict(type='str', required=True),
        content=dict(type='str', required=True)
    )

    result = dict(
        changed=False,
        message=''
    )

    module = AnsibleModule(
        argument_spec=module_args,
        supports_check_mode=True
    )

    if module.check_mode:
        module.exit_json(**result)

    file_path = module.params['path']
    content = module.params['content']

    # Проверка идемпотентности: если файл существует и содержимое совпадает
    if os.path.exists(file_path):
        with open(file_path, 'r') as f:
            if f.read() == content:
                result['message'] = 'File already exists with the same content'
                module.exit_json(**result)

    # Создание директорий, если их нет
    directory = os.path.dirname(file_path)
    if directory and not os.path.exists(directory):
        os.makedirs(directory)

    # Создание/перезапись файла
    with open(file_path, 'w') as f:
        f.write(content)
    
    result['changed'] = True
    result['message'] = 'File created/updated successfully'
    module.exit_json(**result)

def main():
    run_module()

if __name__ == '__main__':
    main()