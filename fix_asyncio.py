import sys
import os

# 修复asyncio问题
asyncio_path = os.path.join(sys.executable.rsplit('\\', 1)[0], 'Lib', 'asyncio', 'windows_events.py')
backup_path = asyncio_path + '.bak'

if os.path.exists(asyncio_path) and not os.path.exists(backup_path):
    with open(asyncio_path, 'r', encoding='utf-8') as f:
        content = f.read()
    
    # 替换有问题的导入
    lines = content.split('\n')
    new_lines = []
    for line in lines:
        if 'import _overlapped' in line:
            new_lines.append('# import _overlapped (patched)')
            new_lines.append('_overlapped = None')
        else:
            new_lines.append(line)
    
    with open(backup_path, 'w', encoding='utf-8') as f:
        f.write('\n'.join(lines))
    
    with open(asyncio_path, 'w', encoding='utf-8') as f:
        f.write('\n'.join(new_lines))
    
    print("Fixed asyncio issue")
else:
    print("Already fixed or file not found")